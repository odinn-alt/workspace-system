# Runbook

Commands run from the root of this repo. Setting it up from nothing is the
[walkthrough](../walkthrough.md).

## Check everything

```powershell
$maps = Get-ChildItem $HOME\Desktop -Directory | Where-Object { Test-Path "$($_.FullName)\AGENTS.md" }
py -3 tools/check_maps.py @($maps.FullName)
py -3 tools/hub_check.py $HOME\.claude\hub
```

Expect `0 errors` from both. Warnings are worth reading; some are deliberate (a map that names a
file created per run).

Folders that hold another tool's own `AGENTS.md` (a vendored app, exported config) can be left
out with `--skip <relative path>`.

## Fix what the checks report

| Report | Fix |
|---|---|
| `no CLAUDE.md beside this map` | `Set-Content -Encoding utf8 <folder>\CLAUDE.md "@AGENTS.md"` |
| `broken link` / `path not found` | update the map to the new path, or remove the line if the thing is gone |
| `map is N lines` | move detail into the file it describes and link to it |
| `missing section(s)` | add the section; a step with no Check is the one to fix first |
| `not listed in INDEX.md` | add `- [name](file.md) - description` to that partition's `INDEX.md` |
| `partition not listed in MEMORY.md` | add a row to the router table |
| `front matter missing` | add `name`, `description` and `metadata: type` |

## New project

```powershell
py -3 tools/new_project.py <folder> --name "<Name>" --description "<one line>"
```

Then add a hub partition if the project will have memories (walkthrough step 3).

## Restructure an existing folder

Use the icm-architect skill ("ICM this folder"). Its order: inventory, find what refers to each
file, write a migration map, get approval, copy and hash-verify, then delete originals to the
Recycle Bin. Run `check_maps.py` on the result.

## Update this public repo

Change the live global rules or hub first. Then bring the change here by hand, without names,
paths with a username, or any real memory, and run both checks on this repo before committing.
