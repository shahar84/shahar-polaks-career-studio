"""Run against an actual server. Only send fictional test content."""
import asyncio
import io
import sys
from pathlib import Path
from zipfile import ZipFile
import httpx
import fitz
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

sample = {"name":"Dana Example", "headline":"Customer Success Specialist", "language":"en",
          "contact":[{"text":"dana@example.org"}],
          "sections":[{"heading":"Profile","paragraphs":["Support specialist who creates practical onboarding guides for new colleagues."]},
                      {"heading":"Experience","entries":[{"title":"Support Specialist","subtitle":"Example Studio","dates":"2022 - 2025","bullets":["Wrote the setup guide for the onboarding team.","Trained two colleagues on ticket triage."]}]},
                      {"heading":"Skills","paragraphs":["Customer onboarding, technical writing and ticket triage"]}]}
hebrew = {"name":"דנה לדוגמה","language":"he","sections":[{"heading":"ניסיון","paragraphs":["הדרכתי שני עובדים חדשים בצוות התמיכה."]}]}


async def check(base, dest):
    async with streamable_http_client(base+"/mcp") as (rx, tx, _), httpx.AsyncClient(timeout=30) as client:
        async with ClientSession(rx,tx) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            assert [t.name for t in tools] == ["export_cv"]
            assert tools[0].annotations.openWorldHint is False
            for i,(cv, theme, fmt) in enumerate([
                    (sample,"classic","both"),(sample,"warm","docx"),
                    (sample,"crimson","pdf"),(sample,"signal","both"),(hebrew,"classic","both"),
                    ({**sample,"sections":sample["sections"][1:]},"warm","both")]):
                result = await session.call_tool("export_cv", {"cv":cv,"theme":theme,"format":fmt})
                assert not result.isError, result.content
                data = result.structuredContent
                assert data["expires_in_seconds"] == 600 and data["theme"] == theme
                assert set(data["downloads"]) == ({"docx","pdf"} if fmt=="both" else {fmt})
                for ext,url in data["downloads"].items():
                    assert url.startswith(base+"/download/")
                    r = await client.get(url)
                    assert r.status_code == 200 and "no-store" in r.headers["cache-control"]
                    assert f'CV.{ext}' in r.headers["content-disposition"]
                    if ext == "docx":
                        xml = ZipFile(io.BytesIO(r.content)).read("word/document.xml").decode()
                        assert cv["name"] in xml and ("w:bidi" in xml if cv==hebrew else "Trained two" in xml)
                    else:
                        with fitz.open(stream=r.content,filetype="pdf") as pdf:
                            text = pdf[0].get_text()
                            assert ("ד" in text if cv==hebrew else "Trained two" in text)
                            if i==0:
                                pdf[0].get_pixmap().save(str(dest/"preview.png"))
                    (dest / f"example-{i}.{ext}").write_bytes(r.content)
                print("PASS",cv["language"], theme,fmt)
            for invalid in [dict(sample,name="[name]"),dict(sample,sections=[]),
                            dict(sample,contact=[{"text":"link","url":"file:///tmp/test"}])]:
                assert (await session.call_tool("export_cv", {"cv":invalid,"format":"both"})).isError
            assert (await client.get(base+"/download/missing")).status_code==404
            print("PASS three invalid CVs and unknown link")


if __name__ == "__main__":
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True,exist_ok=True)
    asyncio.run(check(sys.argv[1].rstrip("/"),dest))
