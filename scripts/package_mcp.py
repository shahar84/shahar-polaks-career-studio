"""Build the MCP edition only after testing an actual deployed service."""
import argparse
import json
import subprocess
import sys
import tempfile
import zipfile
from urllib.parse import urlsplit

import package_public as public

ROOT = public.ROOT
EXPORT = ROOT / "exporter"
DOCS = "70446d2395f4a6e093dfaf9499f2892bbb07825e"
VERSION = "0.14.0"


def manifest(demo=None):
    m = public.listing()
    m["version"] = VERSION
    m["description"] = "Build a CV in English or Hebrew and download editable Word and PDF files."
    ext = m["extensions"]["com.openai"]
    ui = ext["interface"]
    base = f"{m['repository']}/blob/{DOCS}/exporter/public"
    ui.update(websiteURL=base+"/README.md", supportURL=base+"/SUPPORT.md",
              privacyPolicyURL=base+"/PRIVACY.md", shortDescription="Word and PDF CV builder")
    ui["longDescription"] = ui["longDescription"].split("Word and PDF exports")[0] + (
        "Approve your final CV for hosted export and download a Word document, PDF or both "
        "in Classic, Crimson, Warm or Signal. Anyone holding a download link can use it for up to ten minutes.")
    ui["defaultPrompt"] = ["Turn my approved CV into downloadable Word and PDF files.", *public.PROMPTS[1:]]
    ext["publication"]["release_notes"] = "Adds four embedded font pairings for Word and PDF, including Signal, plus David Libre and Alef for Hebrew."
    ext["publication"]["translations"]["he-IL"].update(
        subtitle="קורות חיים ב-Word וב-PDF",
        description="בנו קורות חיים בעברית או באנגלית והתכוננו לראיון. לאחר אישורכם יישלח הנוסח הסופי לשירות הייצוא ליצירת קובצי Word ו-PDF. כל מי שמחזיק בקישור יוכל להוריד את הקובץ למשך עד עשר דקות.")
    review = ext["review"]
    review["test_cases"] = json.loads((EXPORT/"review.json").read_text())
    review["prompts"] = [ui["defaultPrompt"][0], *review["prompts"]]
    if demo:
        if not demo.startswith("https://"):
            raise ValueError("Use a verified HTTPS recording link")
        review["demo_recording_url"] = demo
    return m


def build(base, demo=None):
    origin = urlsplit(base)
    if (origin.scheme != "https" or not origin.hostname or origin.username or origin.password
            or origin.path or origin.query or origin.fragment):
        raise ValueError("Supply a deployed HTTPS origin without paths or credentials")
    with tempfile.TemporaryDirectory() as dest:
        subprocess.run([sys.executable, "-m", "exporter.check", base, dest], cwd=ROOT, check=True)
    public.main()
    with zipfile.ZipFile(ROOT/f"dist/career-studio-public-{public.VERSION}.zip") as z:
        files = {k: z.read(k) for k in z.namelist()}
    m = manifest(demo)
    files["plugin.json"] = json.dumps(m, ensure_ascii=False, indent=2).encode()
    files["mcp.json"] = json.dumps({
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {"career-export": {"type":"streamable-http","url":base+"/mcp"}}
    },indent=2).encode()
    for path in (EXPORT/"public").glob("*.md"):
        files[path.name] = path.read_bytes()
    instructions = (EXPORT/"instructions.md").read_bytes()
    for key in ("skills/shahar-cv-optimizer/SKILL.md","skills/career-studio-start/SKILL.md"):
        header,body = files[key].split(b"\n---\n",1)
        files[key] = header+b"\n---\n\n"+instructions+b"\n"+body.replace(
            b"For repeatable file creation", b"For local fallback only")
    out = ROOT/f"dist/career-studio-mcp-{VERSION}.zip"
    with zipfile.ZipFile(out,"w") as z:
        for name, data in sorted(files.items()):
            z.writestr(zipfile.ZipInfo(name),data,compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(out) as z:
        if z.testzip() or {n:z.read(n) for n in z.namelist()} != files:
            raise ValueError("Damaged ZIP")
    print(out, "Verify portal checks and attestations" if demo else "Draft only. Demo missing.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("origin")
    parser.add_argument("--demo")
    args = parser.parse_args()
    build(args.origin.rstrip("/"), args.demo)
