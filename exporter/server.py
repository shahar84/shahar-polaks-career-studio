"""Single-process, bounded, ephemeral Career Studio MCP export server."""
import asyncio
import json
import os
import secrets
import sys
import tempfile
import time
from collections import deque
from pathlib import Path
from typing import Literal
from urllib.parse import urlsplit

import uvicorn
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations
from pydantic import BaseModel, ConfigDict, Field
from starlette.responses import PlainTextResponse, Response

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins" /
    "shahar-polaks-career-studio/skills/shahar-cv-optimizer/scripts"))
import render_cv

PORT = int(os.getenv("PORT", "7860"))
BASE = os.environ.get("PUBLIC_BASE_URL", "").rstrip("/")
if not BASE and os.getenv("SPACE_HOST"):
    BASE = "https://" + os.environ["SPACE_HOST"]
BASE = BASE or f"http://127.0.0.1:{PORT}"
origin = urlsplit(BASE)
if (not origin.hostname or origin.username or origin.password or origin.path or origin.query
        or origin.fragment or (origin.scheme != "https" and BASE != f"http://127.0.0.1:{PORT}")):
    raise ValueError("Set PUBLIC_BASE_URL to a canonical HTTPS origin")

server = FastMCP("Career Studio Downloads", stateless_http=True, json_response=True,
    log_level="ERROR", max_request_body_size=128*1024,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=True,
        allowed_hosts=[origin.netloc, f"127.0.0.1:{PORT}", f"localhost:{PORT}"],
        allowed_origins=[BASE, "https://chatgpt.com", "https://platform.openai.com"]))
TTL = 600
MIME = {"docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "pdf": "application/pdf"}
files = {}
recent = deque()
gate = asyncio.Semaphore(2)


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)


class Contact(Model):
    text: str
    url: str | None = None


class Entry(Model):
    title: str
    subtitle: str | None = None
    dates: str | None = None
    location: str | None = None
    text: str | None = None
    bullets: list[str] = Field(default_factory=list, max_length=30)


class Section(Model):
    heading: str
    paragraphs: list[str] = Field(default_factory=list, max_length=30)
    entries: list[Entry] = Field(default_factory=list, max_length=30)


class CV(Model):
    name: str
    language: Literal["en", "he"]
    headline: str | None = None
    contact: list[Contact] = Field(default_factory=list, max_length=12)
    sections: list[Section] = Field(min_length=1, max_length=30)


def render(data, theme, output):
    document, _ = render_cv.build_document(data, theme)
    with tempfile.TemporaryDirectory(prefix="cv-") as directory:
        word = Path(directory) / "cv.docx"
        pdf = word.with_suffix(".pdf")
        document.save(word)
        result = {"docx": word.read_bytes()} if output != "pdf" else {}
        if output != "docx":
            try:
                render_cv.export_pdf(word, pdf)
                result["pdf"] = pdf.read_bytes()
            except Exception:
                if not result:
                    raise
        return result


class ExportResult(Model):
    downloads: dict[str, str]
    expires_in_seconds: int
    theme: str
    warning: str


@server.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False,
             openWorldHint=False, idempotentHint=False))
async def export_cv(cv: CV, format: Literal["docx", "pdf", "both"],
                    theme: Literal["classic", "crimson", "warm", "signal"] = "classic") -> ExportResult:
    """Create downloadable CV files from final, user-approved text only. No translation,
    editing, storage account or email delivery. Anyone with a returned link can
    download for up to ten minutes. Include only requested contact information."""
    data = dict(cv.model_dump(exclude_none=True), schema_version=1)
    if len(json.dumps(data, ensure_ascii=False)) > 32000:
        raise ValueError("Shorten the CV before exporting.")
    try:
        render_cv.validate(data)
    except ValueError:
        raise ValueError("Check for placeholders, empty sections or invalid contact links.") from None
    now = time.monotonic()
    while recent and recent[0] <= now - 60:
        recent.popleft()
    if gate.locked() or len(recent) >= 20 or sum(len(v[1]) for v in files.values()) >= 40*1024**2:
        raise ValueError("Export capacity reached. Try again later.")
    recent.append(now)
    async with gate:
        try:
            blobs = await asyncio.to_thread(render, data, theme, format)
        except Exception:
            raise ValueError("Conversion failed. Try Word alone or retry later.") from None
    downloads = {}
    for ext, blob in blobs.items():
        key = secrets.token_urlsafe(32)
        files[key] = (time.monotonic() + TTL, blob, ext)
        asyncio.get_running_loop().call_later(TTL, files.pop, key, None)
        downloads[ext] = f"{BASE}/download/{key}"
    return {"downloads": downloads, "expires_in_seconds": TTL, "theme": theme,
            "warning": "PDF failed. Word is available." if format == "both" and "pdf" not in blobs else ""}


@server.custom_route("/download/{key}", methods=["GET"])
async def download(request):
    item = files.get(request.path_params["key"])
    headers = {"Cache-Control": "private, no-store", "Referrer-Policy": "no-referrer",
               "X-Content-Type-Options": "nosniff", "X-Robots-Tag": "noindex, nofollow"}
    if not item or time.monotonic() >= item[0]:
        return PlainTextResponse("Unavailable or expired. Request a fresh export.", 404, headers=headers)
    _, blob, ext = item
    headers["Content-Disposition"] = f'attachment; filename="CV.{ext}"'
    return Response(blob, media_type=MIME[ext], headers=headers)


@server.custom_route("/", methods=["GET"])
async def health(request):
    return PlainTextResponse("Career Studio | Word and PDF CV downloads | MCP endpoint: /mcp")


app = server.streamable_http_app()
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1" if origin.scheme == "http" else "0.0.0.0",
                port=PORT, access_log=False, log_level="error")
