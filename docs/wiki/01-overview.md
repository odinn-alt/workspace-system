# Overview

## What it is

A set of plain files and three small scripts that make every project folder self-describing.
An agent (or a person) opening a folder cold finds a map (`AGENTS.md`), a contract for the step
it is in (`CONTEXT.md`), the project's memory in one place (the hub), and the repo's history and
how-to in `docs/`. Nothing depends on a vendor: it is folders and Markdown. Claude Code reads it
through `CLAUDE.md` files that point at `AGENTS.md`.

## Where it runs

One Windows 11 PC, across the projects on its Desktop: web products, Roblox games, a trading
tool, a homelab, a local AI stack, a 3D printing workflow and a job search. The memory hub is
under `~/.claude/hub/`.

## Status (2026-12-08)

| Part | State |
|---|---|
| Memory hub | Live since 2026-11-02. 9 partitions, 102 memories, `hub_check.py` 0 errors |
| Project maps | 17 folders mapped; 49 map files checked across them |
| Folder contracts | In the non-code workspaces (3D printing, job search, growth, Roblox docs) |
| Repo docs standard | Every repo has, or has a pull request adding, the wiki, walkthrough and worklog |
| Checks | `check_maps.py` and `hub_check.py` written 2026-12-08; pre-commit hook tested in a scratch repo |

## Who does what

| Who | Part |
|---|---|
| Odinn | The rules, the partitions, the decisions about what is public, approval of every restructure |
| Claude Code | Most of the writing and restructuring, under those rules; the three tools |
| ICM (Van Clief and McDermott) | The folder-contract method and the icm-architect skill this builds on |
