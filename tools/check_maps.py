"""Check that the maps in a project tell the truth.

Usage:
    py -3 tools/check_maps.py <folder> [<folder> ...] [--skip <subfolder>]

--skip takes a path relative to each folder (for example generated config that
contains another tool's AGENTS.md). It can be given more than once.

Walks each folder and reads every AGENTS.md and CONTEXT.md. Reports:

  ERROR  a Markdown link to a local file or folder that does not exist
  ERROR  an AGENTS.md with no CLAUDE.md beside it, or a CLAUDE.md that is not "@AGENTS.md"
  WARN   a backticked path with a slash that does not exist (checked from the
         file's folder, the nearest map's folder, the checked folder and
         your home folder; bare file names, absolute
         paths, placeholders like <name> and owner/repo slugs are skipped)
  WARN   an AGENTS.md over 60 lines
  WARN   a CONTEXT.md missing one of: Inputs, Process, Outputs, Check
         (a CONTEXT.md that starts with front matter is a record entry and is skipped)

Exit code 1 if there is any ERROR, so it can run in a hook or CI.
"""
from __future__ import annotations

import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "_archive", "dist", "build"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TICK_RE = re.compile(r"`([^`\s]+)`")
PATHLIKE = re.compile(r"(/|\\)|\.(md|py|ps1|sh|json|jsonl|yml|yaml|toml|txt|cfg|conf)$")
SECTIONS = ("Inputs", "Process", "Outputs", "Check")
MAX_MAP_LINES = 60
HOME = os.path.expanduser("~")


def strip_code_blocks(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def exists_from(bases: list[str], target: str) -> bool:
    target = target.replace("\\", "/").rstrip("/")
    return any(os.path.exists(os.path.normpath(os.path.join(b, target))) for b in bases)


def check_file(path: str, map_dir: str, root: str, out: list[tuple[str, str, str]]) -> None:
    here = os.path.dirname(path)
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        raw = fh.read()
    text = strip_code_blocks(raw)

    for target in LINK_RE.findall(text):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue
        target = target.split("#")[0]
        if target and not exists_from([here], target):
            out.append(("ERROR", path, f"broken link: {target}"))

    for token in TICK_RE.findall(text):
        if not PATHLIKE.search(token) or re.search(r"[<>*{}$%|]|YYYY|MMDD|(?<![A-Za-z])NN(?![A-Za-z])", token):
            continue
        if token.startswith(("~", "/", "http")) or re.match(r"^[A-Za-z]:", token):
            continue  # absolute or home paths are machine-specific; not checked
        norm = token.replace("\\", "/")
        if "/" not in norm.rstrip("/"):
            continue  # a bare file name usually means "the one in this run's folder"
        bases = [here, map_dir, root, HOME]
        if (re.fullmatch(r"[\w.-]+/[\w.-]+", norm) and not os.path.splitext(norm)[1]
                and not exists_from(bases, norm.split("/")[0])):
            continue  # owner/repo slug, not a path
        if not exists_from(bases, token):
            out.append(("WARN", path, f"path not found: {token}"))

    name = os.path.basename(path)
    if name == "AGENTS.md":
        lines = raw.count("\n") + 1
        if lines > MAX_MAP_LINES:
            out.append(("WARN", path, f"map is {lines} lines (aim for under {MAX_MAP_LINES})"))
        claude = os.path.join(here, "CLAUDE.md")
        if not os.path.exists(claude):
            out.append(("ERROR", path, "no CLAUDE.md beside this map"))
        else:
            with open(claude, encoding="utf-8-sig", errors="replace") as fh:
                if fh.read().strip() != "@AGENTS.md":
                    out.append(("ERROR", claude, 'CLAUDE.md should be the one line "@AGENTS.md"'))
    elif name == "CONTEXT.md" and not raw.startswith("---"):
        # front matter marks a record entry in a record library; those have no stage sections
        missing = [s for s in SECTIONS if not re.search(rf"^##\s+{s}\b", raw, re.M)]
        if missing:
            out.append(("WARN", path, "missing section(s): " + ", ".join(missing)))


def nearest_map(folder: str, root: str) -> str:
    """The closest folder at or above `folder` (inside `root`) that has an AGENTS.md."""
    cur = folder
    while True:
        if os.path.exists(os.path.join(cur, "AGENTS.md")):
            return cur
        if os.path.normcase(cur) == os.path.normcase(root) or os.path.dirname(cur) == cur:
            return root
        cur = os.path.dirname(cur)


def walk(root: str, out: list[tuple[str, str, str]], skip: set[str]) -> int:
    seen = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS
                             and os.path.normcase(os.path.join(dirpath, d)) not in skip)
        map_dir = nearest_map(dirpath, root)
        for name in ("AGENTS.md", "CONTEXT.md"):
            if name in filenames:
                seen += 1
                check_file(os.path.join(dirpath, name), map_dir, root, out)
    return seen


def main(argv: list[str]) -> int:
    skip: set[str] = set()
    roots: list[str] = []
    it = iter(argv)
    for arg in it:
        if arg == "--skip":
            roots_hint = next(it, "")
            skip.add(roots_hint)
        else:
            roots.append(arg)
    if not roots:
        print(__doc__)
        return 2
    out: list[tuple[str, str, str]] = []
    total = 0
    for root in roots:
        root = os.path.abspath(root)
        skips = {os.path.normcase(os.path.abspath(os.path.join(root, s))) for s in skip}
        total += walk(root, out, skips)
    out = list(dict.fromkeys(out))  # a path named twice in one file is reported once
    for level, path, msg in out:
        print(f"{level:5}  {os.path.relpath(path)}: {msg}")
    errors = sum(1 for o in out if o[0] == "ERROR")
    warns = len(out) - errors
    print(f"\n{total} map files checked, {errors} errors, {warns} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
