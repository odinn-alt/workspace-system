"""Start a new project with the full doc set on day one.

Usage:
    py -3 tools/new_project.py <folder> --name "Name" --description "One line."

Copies templates/project/ into <folder>, filling {{name}}, {{description}},
{{date}} and {{month}}. The worklog template becomes docs/worklog/<YYYY-MM>.md.
Never overwrites: if any target file already exists it lists them and stops,
so it is safe to run on a folder that already has some of the files
(use --fill-missing to write only the ones that are absent).
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(os.path.dirname(HERE), "templates", "project")


def plan(dest: str, month: str) -> list[tuple[str, str]]:
    pairs = []
    for dirpath, _, files in os.walk(TEMPLATE):
        for f in sorted(files):
            src = os.path.join(dirpath, f)
            rel = os.path.relpath(src, TEMPLATE)
            if f == "MONTH.md":
                rel = os.path.join(os.path.dirname(rel), f"{month}.md")
            pairs.append((src, os.path.join(dest, rel)))
    return pairs


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--name", required=True)
    ap.add_argument("--description", required=True)
    ap.add_argument("--fill-missing", action="store_true", help="write only files that do not exist yet")
    args = ap.parse_args(argv)

    today = dt.date.today()
    values = {
        "{{name}}": args.name,
        "{{description}}": args.description,
        "{{date}}": today.isoformat(),
        "{{month}}": today.strftime("%Y-%m"),
    }
    pairs = plan(os.path.abspath(args.folder), values["{{month}}"])
    existing = [d for _, d in pairs if os.path.exists(d)]
    if existing and not args.fill_missing:
        print("These already exist; nothing written (use --fill-missing to add only the rest):")
        for d in existing:
            print("  " + os.path.relpath(d))
        return 1

    written = 0
    for src, dst in pairs:
        if os.path.exists(dst):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(src, encoding="utf-8-sig") as fh:
            text = fh.read()
        for key, val in values.items():
            text = text.replace(key, val)
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        written += 1
        print("wrote " + os.path.relpath(dst))
    print(f"\n{written} files written, {len(existing)} left as they were")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
