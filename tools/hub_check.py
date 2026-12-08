"""Check a memory hub for drift.

Usage:
    py -3 tools/hub_check.py <hub folder>

A hub is a folder with a router file (MEMORY.md) and one subfolder per project
("partition"). Each partition has an INDEX.md that lists its memory files, one
line each. See docs/wiki/03-architecture.md.

Reports:

  ERROR  no MEMORY.md router at the hub root
  ERROR  a memory file at the hub root (only MEMORY.md belongs there)
  ERROR  a partition with no INDEX.md
  ERROR  a partition that the router does not mention
  ERROR  an INDEX.md line that links to a file that does not exist
  ERROR  a memory file that its INDEX.md does not list (it will never be found)
  ERROR  a memory file without front matter name / description / metadata.type
  WARN   a type other than user, feedback, project, reference
  WARN   a front matter name that does not match the file name
  INFO   [[links]] that do not match any memory yet (allowed: they mark gaps)

Prints a count per partition. Exit code 1 if there is any ERROR.
Only file names and counts are printed, never memory contents.
"""
from __future__ import annotations

import os
import re
import sys

TYPES = {"user", "feedback", "project", "reference"}
LINK_RE = re.compile(r"\]\(([^)\s#]+\.md)\)")
WIKI_RE = re.compile(r"\[\[([^\]]+)\]\]")


def front_matter(text: str) -> dict[str, str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^\s*([A-Za-z_]+):\s*(.*)$", line)
        if km:
            out[km.group(1)] = km.group(2).strip().strip('"')
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    hub = os.path.abspath(argv[0])
    issues: list[tuple[str, str]] = []
    router = os.path.join(hub, "MEMORY.md")
    router_text = ""
    if not os.path.exists(router):
        issues.append(("ERROR", "no MEMORY.md router at the hub root"))
    else:
        with open(router, encoding="utf-8-sig", errors="replace") as fh:
            router_text = fh.read()

    for name in sorted(os.listdir(hub)):
        if name.endswith(".md") and name != "MEMORY.md":
            issues.append(("ERROR", f"{name}: memory file at the hub root; move it into a partition"))

    partitions = sorted(d for d in os.listdir(hub)
                        if os.path.isdir(os.path.join(hub, d)) and not d.startswith("."))
    names: set[str] = set()
    wiki_links: list[tuple[str, str]] = []
    counts: list[tuple[str, int]] = []

    for part in partitions:
        pdir = os.path.join(hub, part)
        index = os.path.join(pdir, "INDEX.md")
        files = sorted(f for f in os.listdir(pdir) if f.endswith(".md") and f != "INDEX.md")
        counts.append((part, len(files)))
        if router_text and f"{part}/" not in router_text and f"`{part}`" not in router_text:
            issues.append(("ERROR", f"{part}/: partition not listed in MEMORY.md"))
        if not os.path.exists(index):
            issues.append(("ERROR", f"{part}/: no INDEX.md"))
            listed: set[str] = set()
        else:
            with open(index, encoding="utf-8-sig", errors="replace") as fh:
                listed = set(LINK_RE.findall(fh.read()))
            for target in sorted(listed):
                if not os.path.exists(os.path.normpath(os.path.join(pdir, target))):
                    issues.append(("ERROR", f"{part}/INDEX.md: links to missing {target}"))
        for f in files:
            rel = f"{part}/{f}"
            if f not in listed:
                issues.append(("ERROR", f"{rel}: not listed in {part}/INDEX.md"))
            with open(os.path.join(pdir, f), encoding="utf-8-sig", errors="replace") as fh:
                text = fh.read()
            fm = front_matter(text)
            missing = [k for k in ("name", "description", "type") if not fm.get(k)]
            if missing:
                issues.append(("ERROR", f"{rel}: front matter missing {', '.join(missing)}"))
            if fm.get("type") and fm["type"] not in TYPES:
                issues.append(("WARN", f"{rel}: type '{fm['type']}' is not one of {sorted(TYPES)}"))
            if fm.get("name"):
                names.add(fm["name"])
                if fm["name"] != f[:-3]:
                    issues.append(("WARN", f"{rel}: name '{fm['name']}' differs from file name"))
            names.add(f[:-3])
            for link in WIKI_RE.findall(text):
                wiki_links.append((rel, link.strip()))

    for rel, link in wiki_links:
        if link not in names:
            issues.append(("INFO", f"{rel}: [[{link}]] has no memory yet"))

    for level, msg in issues:
        print(f"{level:5}  {msg}")
    print()
    print("| Partition | Memories |")
    print("|---|---:|")
    for part, n in counts:
        print(f"| {part} | {n} |")
    print(f"| **total** | **{sum(n for _, n in counts)}** |")
    errors = sum(1 for lvl, _ in issues if lvl == "ERROR")
    warns = sum(1 for lvl, _ in issues if lvl == "WARN")
    print(f"\n{len(partitions)} partitions, {errors} errors, {warns} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
