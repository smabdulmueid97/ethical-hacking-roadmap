"""Documentation checker. Reads markdown only and sends no network traffic."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANNED = ["delve", "landscape", "pivotal", "underscores", "multifaceted", "crucial", "novel", "seamless", "robust"]

def markdown_files():
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)

def internal_links(text):
    return [m.group(1) for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text) if not m.group(1).startswith(("http://", "https://", "#", "mailto:"))]

def check():
    errors = []
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "Legal and authorised testing only" not in readme:
        errors.append("README disclaimer missing")
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        if "\u2014" in text or "\u2013" in text:
            errors.append(f"em dash in {path.relative_to(ROOT)}")
        low = text.lower()
        for word in BANNED:
            if re.search(rf"\b{word}\b", low):
                errors.append(f"banned word {word} in {path.relative_to(ROOT)}")
        for link in internal_links(text):
            target = (path.parent / link.split("#")[0]).resolve()
            if not target.exists():
                errors.append(f"broken link {link} in {path.relative_to(ROOT)}")
    for phase in sorted((ROOT / "phases").glob("*.md")):
        text = phase.read_text(encoding="utf-8")
        if "## Gate" not in text:
            errors.append(f"Gate missing in {phase.name}")
        if "## Defender view" not in text:
            errors.append(f"Defender view missing in {phase.name}")
    return errors

if __name__ == "__main__":
    found = check()
    if found:
        print("\n".join(found))
        sys.exit(1)
    print(f"Docs check passed for {len(markdown_files())} markdown files.")
