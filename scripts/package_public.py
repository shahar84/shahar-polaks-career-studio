"""Build the skills-only public edition independently of the private installer."""

import json
import struct
import zipfile

from package_plugin import PLUGIN, ROOT, included, validate_repository

PUBLIC = ROOT / "public"
VERSION = "0.15.0"
DOCS = "fdaa275a924d3280bb156c9d1ca2ad58f2c0b5a3"
PROMPTS = [
    "Help me build an English CV from scratch. I don't have a job posting yet.",
    "Compare my CV with this job posting and show me the three most important changes.",
    "Practice a behavioral interview with me, one question at a time.",
]


def listing():
    manifest = json.loads((PLUGIN / "plugin.json").read_text())
    manifest["version"] = VERSION
    base = f"{manifest['repository']}/blob/{DOCS}/public"
    ext = manifest["extensions"]["com.openai"]
    del ext["apps"]
    ext["interface"].update(
        shortDescription="CV builder & interview coach",
        longDescription=(
            "Start with rough notes, an existing CV or a job posting. Career Studio asks "
            "one or two questions at a time about what you did and what changed. "
            "Build a complete English CV even if you haven't picked a vacancy. "
            "Discuss your experience in Hebrew or English and request a Hebrew CV if you prefer.\n\n"
            "Compare your experience with a job description, rewrite LinkedIn sections or "
            "practice interview answers. Separate your contribution from team results "
            "and flag claims that need confirmation.\n\n"
            "Paste text or upload documents. Page research uses tools available in your chat. "
            "Word and PDF exports depend on available document tools."
        ),
        defaultPrompt=PROMPTS,
        websiteURL=f"{base}/README.md",
        supportURL=f"{base}/SUPPORT.md",
        privacyPolicyURL=f"{base}/PRIVACY.md",
        logoDark="./assets/icon-dark.png",
        composerIconDark="./assets/icon-dark.png",
        brandColor="#103362",
        brandColorDark="#BB9BFF",
    )
    ext["review"] = {
        "commerce": False,
        "commerce_description": "Career Studio offers no purchases and processes no payments.",
        "prompts": PROMPTS + [
            "Our team shortened onboarding from five days to three. I wrote the guide. Write one CV bullet.",
            "Correction: we never measured that change. Update my CV and interview pitch.",
            "I trained two colleagues in support. Write a LinkedIn headline for a move into customer success.",
            "בואו נבנה קורות חיים באנגלית. עבדתי שנתיים בתמיכה ואין לי משרה ספציפית.",
        ],
    }
    ext["publication"] = {
        "countries": [],
        "release_notes": "Standalone edition with four CV layouts, embedded fonts, a Hebrew preview, and local Word and PDF generation where supported.",
        "translations": {"he-IL": {
            "subtitle": "בניית קורות חיים והכנה לראיון",
            "description": "אפשר להתחיל עם ניסיון תעסוקתי, קורות חיים או מודעת דרושים. השיחה מתנהלת בעברית או באנגלית, וקורות החיים נכתבים באנגלית כברירת מחדל. אפשר לבקש גרסה בעברית, לשפר את פרופיל הלינקדאין ולתרגל תשובות לראיון. מחקר וייצוא קבצים תלויים בכלים הזמינים בשיחה.",
        }},
    }
    return manifest


def verify(path, files):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if sorted(names) != sorted(files) or archive.testzip():
            raise ValueError("Archive inventory or integrity failure")
        if any(name.startswith(".") for name in names):
            raise ValueError("Unexpected hidden file or compatibility manifest")
        for name in names:
            if archive.read(name) != files[name]:
                raise ValueError(name)
        manifest = json.loads(archive.read("plugin.json"))
        ext = manifest["extensions"]["com.openai"]
        if "apps" in manifest or "apps" in ext or manifest != listing():
            raise ValueError("Unexpected bindings or listing metadata")
        if "mcpServers" in manifest or "mcpServers" in ext or "mcp.json" in names:
            raise ValueError("The standalone ZIP cannot require an MCP server")
        guide = "skills/shahar-cv-optimizer/assets/cv-design-examples/type-guide.pdf"
        if not archive.read(guide).startswith(b"%PDF-"):
            raise ValueError("Missing layout guide")
        ui = ext["interface"]
        for key, limit in [("displayName", 30), ("shortDescription", 30),
                           ("longDescription", 4000), ("developerName", 80)]:
            if not 0 < len(ui[key]) <= limit:
                raise ValueError(key)
        for key in ("logo", "composerIcon", "logoDark", "composerIconDark"):
            data = archive.read(ui[key].removeprefix("./"))
            w, h = struct.unpack(">II", data[16:24])
            if data[:8] != b"\x89PNG\r\n\x1a\n" or w != h or not 256 <= w <= 1024 or len(data) > 1024**2:
                raise ValueError(key)
        archive.getinfo(ext["onboardingSkill"].removeprefix("./"))
        if len([n for n in names if n.endswith("/SKILL.md")]) != 3:
            raise ValueError("Expected three skills")


def main():
    errors = validate_repository()
    if errors:
        raise ValueError(errors)
    files = {p.relative_to(PLUGIN).as_posix(): p.read_bytes()
             for p in (PLUGIN / "skills").rglob("*") if included(p)}
    files["plugin.json"] = json.dumps(listing(), indent=2, ensure_ascii=False).encode()
    files["LICENSE"] = (PLUGIN / "LICENSE").read_bytes()
    files["assets/career-studio-icon.png"] = (PUBLIC / "icon-light.png").read_bytes()
    files["assets/icon-dark.png"] = (PUBLIC / "icon-dark.png").read_bytes()
    for name in ("README.md", "PRIVACY.md", "SUPPORT.md"):
        files[name] = (PUBLIC / name).read_bytes()
    dest = ROOT / "dist" / f"career-studio-public-{VERSION}.zip"
    dest.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(dest, "w") as archive:
        for name, data in sorted(files.items()):
            archive.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED)
    verify(dest, files)
    print(f"Verified {dest} ({len(files)} files)")


if __name__ == "__main__":
    main()
