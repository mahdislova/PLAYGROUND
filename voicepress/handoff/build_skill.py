"""Package the voicepress skill as a self-contained folder + zip for uploading to claude.ai.

Usage (from voicepress/):  python3 handoff/build_skill.py
Output: handoff/voicepress-skill.zip  (upload in claude.ai: Settings > Capabilities > Skills)
"""
import glob, re, shutil, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / ".claude/skills/voicepress/SKILL.md"
OUT = Path("handoff/voicepress-skill"); shutil.rmtree(OUT, ignore_errors=True)
(OUT / "references").mkdir(parents=True); (OUT / "scripts").mkdir()

skill = SRC.read_text()
# Repo paths -> packaged paths.
skill = (skill
    .replace("`voicepress/voices/voice-relaxed/bible.md`", "`references/bible-relaxed.md`")
    .replace("`voicepress/voices/voice-relaxed/samples/own-10-the-march-to-nazarovo.md`", "`references/benchmark-march-to-nazarovo.md`")
    .replace("`voicepress/voices/voice-a/bible.md`", "`references/bible-voice-a.md`")
    .replace("`voicepress/voices/voice-a/samples/`", "`references/samples-voice-a.md`")
    .replace("`voicepress/voicepress/craft.md`", "`references/craft.md`"))
skill += """
## Packaged copy (claude.ai)

In this packaged skill the files above live in `references/`. To run the line checks, unzip
`scripts/voicepress-engine.zip` into a working folder, `pip install pyyaml`, and run the `lint` and
`author-pass` commands from that folder (voices are under `voices/`). If code can't run, apply the
checklist in `references/checks.md` by hand.
"""
(OUT / "SKILL.md").write_text(skill)
R = OUT / "references"
shutil.copy("voices/voice-relaxed/bible.md", R / "bible-relaxed.md")
shutil.copy("voices/voice-relaxed/samples/own-10-the-march-to-nazarovo.md", R / "benchmark-march-to-nazarovo.md")
shutil.copy("voices/voice-a/bible.md", R / "bible-voice-a.md")
shutil.copy("voicepress/craft.md", R / "craft.md")
shutil.copy("handoff/chatgpt-relaxed/04-checks-and-targets.md", R / "checks.md")
(R / "samples-voice-a.md").write_text("\n\n---\n\n".join(Path(f).read_text() for f in sorted(glob.glob("voices/voice-a/samples/own-*.md"))))
shutil.copy("handoff/chatgpt/voicepress-engine.zip", OUT / "scripts/voicepress-engine.zip")

z = Path("handoff/voicepress-skill.zip"); z.unlink(missing_ok=True)
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
    for p in sorted(OUT.rglob("*")):
        if p.is_file():
            f.write(p, Path("voicepress") / p.relative_to(OUT))
print("wrote", z)
