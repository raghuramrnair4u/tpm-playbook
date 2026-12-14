#!/usr/bin/env python3
"""Package every skill folder into dist/<skill>.zip so it can be uploaded to a
Claude app that accepts custom skills, or shared on its own.

    python3 scripts/package_skills.py            # all skills
    python3 scripts/package_skills.py raid-log   # one skill

Each zip contains <skill>/SKILL.md and <skill>/template.md.
"""
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
DIST = os.path.join(ROOT, "dist")


def package(name: str) -> str:
    src = os.path.join(SKILLS, name)
    if not os.path.isfile(os.path.join(src, "SKILL.md")):
        sys.exit(f"{name}: no SKILL.md")
    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, f"{name}.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(src)):
            z.write(os.path.join(src, f), arcname=f"{name}/{f}")
    return out


def main():
    names = sys.argv[1:] or sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
    for n in names:
        print("packaged", os.path.relpath(package(n), ROOT))


if __name__ == "__main__":
    main()
