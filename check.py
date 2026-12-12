"""Check public skill boundaries and optionally build standalone archives."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re

ROOT = Path(__file__).resolve().parent
KEYS = dict(audit="impressions", carousel="PDF", comment="manual", dm="invitation",
            human="uncertainty", inbox="suspicious", plan="slots", post="get_post",
            profile="unknown", reply="answered", repurpose="source")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(pack=False):
    folder = ROOT / "skills"
    names = {"li-" + key for key in KEYS}
    require({p.name for p in folder.iterdir()} == names, "Unexpected folder list")
    for key, marker in KEYS.items():
        name = "li-" + key
        src = folder / name / "SKILL.md"
        require(list(src.parent.iterdir()) == [src], name + " unexpected files")
        text = src.read_text(encoding="utf-8")
        head = "---\nname: " + name + "\ndescription: "
        require(text.startswith(head) and "\n---\n\n#" in text, name + " metadata")
        require(marker in text and "Never automate engagement" in text, name + " scope")
        require(not re.search(r"@[a-z0-9.-]+\.[a-z]+|/home/|/workspace/|[a-f0-9]{24,}|Thapelo|Mahloko|Bearer ",text,re.I), name + " possible private data")
        if pack:
            out = ROOT / "dist" / (name + ".zip")
            out.parent.mkdir(exist_ok=True)
            with ZipFile(out, "w", ZIP_DEFLATED) as z:
                z.write(src, "SKILL.md")
                z.write(ROOT / "LICENSE", "LICENSE")
            with ZipFile(out) as z:
                require(z.testzip() is None and z.read("SKILL.md") == src.read_bytes(), name)
        print("PASS", name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", action="store_true")
    check(parser.parse_args().pack)
