#!/usr/bin/env python3
"""
Validate a built skill folder and package it as YYYYMMDD_<skill-name>.skill (a zip file).

Usage:
  python scripts/package_skill.py work/<skill-name> [--out <dir>]

Checks:
  - SKILL.md exists and starts with YAML frontmatter containing name and description
  - the folder name matches the frontmatter name
  - no template leftovers ("{{" placeholders or "<!-- Q" comments) in any .md file
The zip contains the folder itself (<skill-name>/SKILL.md, <skill-name>/references/...).
"""
import argparse
import datetime
import os
import re
import sys
import zipfile


def fail(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--out", default=".")
    args = ap.parse_args()

    folder = os.path.normpath(args.folder)
    name = os.path.basename(folder)
    skill_md = os.path.join(folder, "SKILL.md")
    if not os.path.isfile(skill_md):
        fail(f"{skill_md} not found")

    text = open(skill_md, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail("SKILL.md must start with YAML frontmatter between '---' lines")
    front = m.group(1)
    nm = re.search(r"^name:\s*(\S+)", front, re.M)
    if not nm:
        fail("frontmatter has no 'name'")
    if not re.search(r"^description:", front, re.M):
        fail("frontmatter has no 'description'")
    if nm.group(1) != name:
        fail(f"folder name '{name}' differs from frontmatter name '{nm.group(1)}'")

    problems = []
    for root, _, files in os.walk(folder):
        for f in files:
            if f.endswith(".md"):
                p = os.path.join(root, f)
                for i, line in enumerate(open(p, encoding="utf-8"), 1):
                    if "{{" in line or "<!-- Q" in line:
                        problems.append(f"{os.path.relpath(p, folder)}:{i}: {line.strip()[:80]}")
    if problems:
        print("Template leftovers found:")
        print("\n".join(problems))
        fail("fill or remove all placeholders and question comments first")

    out = os.path.join(args.out, f"{datetime.date.today():%Y%m%d}_{name}.skill")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(folder):
            for f in sorted(files):
                p = os.path.join(root, f)
                z.write(p, os.path.join(name, os.path.relpath(p, folder)).replace(os.sep, "/"))
    print("written " + out)
    with zipfile.ZipFile(out) as z:
        for i in z.infolist():
            print(f"  {i.filename} ({i.file_size} bytes)")


if __name__ == "__main__":
    main()
