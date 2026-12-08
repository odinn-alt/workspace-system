# Walkthrough: set up the workspace system from zero

Last followed: 2026-12-08 on Windows 11. Steps 2, 3, 7, 8 and 10 were run in a scratch folder
that day; the rest describe the live setup they came from. Commands are PowerShell; on macOS or
Linux use `python3` for `py -3` and `ln -s` for the junction.

Each step ends with a **Check**. If a check fails, stop and fix it before going on.

## 1. Install the tools

You need Claude Code, Git and Python 3 (standard library only, nothing to pip install).

```powershell
claude --version
git --version
py -3 --version
```

**Check:** all three print a version. On Windows, if `python` opens the Microsoft Store, use
`py -3`: the `python` alias is a Store shortcut, not Python.

## 2. Get this repo

```powershell
git clone https://github.com/odinn-alt/workspace-system.git $HOME\workspace-system
cd $HOME\workspace-system
py -3 tools/check_maps.py . --skip templates
py -3 tools/hub_check.py hub-example
```

**Check:** both end with `0 errors`. `hub_check.py` prints a table with `_global` 1 and
`example-project` 2.

## 3. Make the memory hub

The hub is one folder for all memory, one subfolder ("partition") per project.

```powershell
$hub = "$HOME\.claude\hub"
New-Item -ItemType Directory -Force "$hub\_global" | Out-Null
Copy-Item hub-example\MEMORY.md $hub\MEMORY.md
Set-Content -Encoding utf8 "$hub\_global\INDEX.md" "# _global: memory index`n"
```

Edit `$hub\MEMORY.md`: replace the `example-project` row with one row per real project. For each
project, make its folder and an `INDEX.md`:

```powershell
New-Item -ItemType Directory -Force "$hub\my-project" | Out-Null
Set-Content -Encoding utf8 "$hub\my-project\INDEX.md" "# my-project: memory index`n"
```

**Check:** `py -3 tools/hub_check.py $hub` ends with `0 errors`. If it says a partition is not
listed in `MEMORY.md`, add its row.

If you already have memories, move each file into its partition, add one line for it to that
`INDEX.md` (`- [name](file.md) - one-line description`), back up the old folders first, and run
the check again.

## 4. Point Claude Code's memory at the hub

Claude Code keeps auto-memory per folder, in `~/.claude/projects/<folder-id>/memory/`. Replace
each of those `memory` folders with a link to the hub, so every folder sees the same router.

```powershell
$proj = "$HOME\.claude\projects\<folder-id>"
Move-Item "$proj\memory" "$proj\memory.bak"
New-Item -ItemType Junction -Path "$proj\memory" -Target $hub
```

**Check:** `(Get-Item "$proj\memory").LinkType` prints `Junction`, and
`Get-Content "$proj\memory\MEMORY.md" -TotalCount 1` prints the hub router's title.

## 5. Install the global rules

```powershell
if (Test-Path $HOME\.claude\CLAUDE.md) { Copy-Item $HOME\.claude\CLAUDE.md $HOME\.claude\CLAUDE.md.bak }
Copy-Item global\CLAUDE.md $HOME\.claude\CLAUDE.md
```

Edit it: put your name in for "the owner", and add any rule of your own. Keep it short: rules
that belong to one project go in that project's `AGENTS.md`, not here.

**Check:** start a new Claude Code session anywhere and ask "where does memory live, and what do
you read first?". It should name `~/.claude/hub/`, `_global/INDEX.md` and the one partition for
the project you name.

## 6. Install the ICM skill

```powershell
git clone https://github.com/RinDig/icm-architect.git $HOME\.claude\skills\icm-architect
```

**Check:** in a new session, ask "ICM this folder" in a test folder. The skill should load and
start by asking about or inventorying the folder, not by creating files.

## 7. Map an existing project

In the project root, write `AGENTS.md` (copy `templates/project/AGENTS.md` and fill it in, or
let the icm-architect skill write it) and a one-line `CLAUDE.md`:

```powershell
Set-Content -Encoding utf8 ..\my-project\CLAUDE.md "@AGENTS.md"
py -3 tools/check_maps.py ..\my-project
```

Keep the map under 60 lines: a table of paths, how to test, the hard rules. Link to rule files
rather than copying them.

**Check:** `0 errors`. Fix every `path not found` warning or remove the stale line.

## 8. Start a new project with the full doc set

```powershell
py -3 tools/new_project.py ..\new-thing --name "New thing" --description "What it is, in one line."
py -3 tools/check_maps.py ..\new-thing
```

**Check:** it writes 12 files, the check ends with `0 errors`, and
`Get-ChildItem ..\new-thing -Recurse -File | Select-String -SimpleMatch "{{"` finds nothing. Running the same
command again refuses and lists the files that exist.

## 9. Give each working folder a contract

For a folder that is one step of a process (or one shelf of same-shaped files), copy
`templates/workspace/CONTEXT.md` into it and fill in Inputs, Process, Outputs and Check. See
`examples/print-pipeline/` for two filled in.

**Check:** `check_maps.py` shows no `missing section` warnings. Then the walk test: open a fresh
chat in that folder with no other instruction and ask "what is this folder for, and what would
you do next?". The answer should come from the files alone and match what you would say.

## 10. Keep it true

- End each working session with a worklog entry in `docs/worklog/YYYY-MM.md` (Done, Tested,
  Shipped, Open).
- Run the map check before every commit with a git hook. In the project:

```sh
#!/bin/sh
py -3 "C:/path/to/workspace-system/tools/check_maps.py" . >/dev/null || { echo "map check failed: run check_maps.py"; exit 1; }
```

Save it as `.git/hooks/pre-commit`.

**Check:** add `[x](missing.md)` to `AGENTS.md` and try to commit. The commit is refused with
"map check failed". Remove the line and it goes through.
