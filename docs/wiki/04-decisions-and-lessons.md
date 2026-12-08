# Decisions and lessons

## Decisions

| Date | Decision | Why | Instead of |
|---|---|---|---|
| 2026-11-02 | One hub, partitioned by project | Every chat sees the same memory wherever it opens; partitions keep projects apart | One memory folder per working folder |
| 2026-11-02 | Partition picked from the request, not the folder | Chats are often opened in the wrong folder | Trusting the working directory |
| 2026-12-08 | `AGENTS.md` as the map name, `CLAUDE.md` is one line pointing to it | `AGENTS.md` is what most agents read; one file, no copies | Separate files per tool |
| 2026-12-08 | Code repos get a map only, no stage folders | Code already has its structure; scheduled tasks depend on paths | Restructuring every repo into numbered steps |
| 2026-12-08 | Keep the owner's own folder names where they already were the steps (3D printing) | Renaming breaks muscle memory and hard-coded paths for no gain | Numbered stage folders everywhere |
| 2026-12-08 | Wiki in `docs/wiki/`, not GitHub's wiki | GitHub Free has no wiki on private repos; in-repo pages go through pull requests | GitHub wiki |
| 2026-12-08 | Walkthrough separate from runbook | Building from zero and keeping it running are different readers | One "docs" page |
| 2026-12-08 | Checks are scripts, standard library only | Runs anywhere with Python, in a hook, with nothing to install | Prose rules only |

## Lessons

- **Maps drift without anyone noticing.** The first run of `check_maps.py` over 17 folders found
  a project with an `AGENTS.md` but no `CLAUDE.md` (so Claude Code never loaded the map there)
  and paths in maps that no longer existed. Both had been missed by reading.
- **Placeholders look like broken paths.** The checker first flagged `applications/YYYY-MM-company/`
  and `batch-NN.json`. It now skips `<...>`, `YYYY`, `MMDD` and `NN` patterns, owner/repo slugs
  and bare file names.
- **PowerShell 5.1 writes a byte-order mark with `-Encoding utf8`.** A `CLAUDE.md` written that
  way did not equal `@AGENTS.md` to a naive check. The tools read with `utf-8-sig`.
- **`python` on Windows can be the Microsoft Store shortcut.** Every command uses `py -3`.
- **An allowlist `.gitignore` hides new files.** One private repo ignores everything not listed;
  its new `CLAUDE.md` and `docs/` folder needed their own allow lines before git saw them.
- **Commit emails are public.** Public repos use the GitHub noreply address, set per repo before
  the first commit. One repo had to be rewritten before it was pushed.
- **Restructure by copy, never by move.** Copy, hash-check, then delete to the Recycle Bin. A
  failed move in the middle leaves you not knowing which copy is current.
