# Architecture

## The four layers

```mermaid
flowchart TB
  G["Global rules<br/>~/.claude/CLAUDE.md"] --> R["Hub router<br/>hub/MEMORY.md"]
  R --> P1["_global/INDEX.md"]
  R --> P2["&lt;project&gt;/INDEX.md"]
  P2 --> MF["memory files"]
  G --> A["&lt;project&gt;/AGENTS.md"]
  A --> CX["&lt;folder&gt;/CONTEXT.md"]
  A --> DOC["docs/: wiki, walkthrough, worklog"]
```

| Layer | Scope | Changes how often | Holds |
|---|---|---|---|
| Global rules | every session | rarely | where things live and how to work |
| Memory hub | one partition per project | most sessions | decisions, feedback, facts that are not in any repo |
| `AGENTS.md` | one project | when the layout changes | layout table, how to test, hard rules |
| `CONTEXT.md` | one folder | when the step changes | Inputs, Process, Outputs, Check |
| `docs/` | one repo | every session (worklog) | history, architecture, runbook, metrics |

## How a session moves through it

1. Claude Code loads `~/.claude/CLAUDE.md` and the hub router (the folder's memory is a junction
   to the hub, so the router is what it sees).
2. From the request, it picks one partition and reads that `INDEX.md`, then only the memories
   that bear on the task.
3. In the project, `CLAUDE.md` (`@AGENTS.md`) pulls in the map. The map routes the task to a
   folder; that folder's `CONTEXT.md` says what to load and what not to.
4. The work ends at the folder's Check.
5. Before the session ends: map updated if the layout changed, a memory saved if something was
   decided, a worklog entry written.

## One home per fact

A fact lives in exactly one of these places. Repo facts (layout, commands, history) live in the
repo. The hub keeps only what no repo records: preferences, decisions made in conversation,
pointers to the repo file that holds the rest. When a project gains an `AGENTS.md`, the
facts it now holds are removed from memory and replaced with a pointer.

## Safety design

| Risk | Guard |
|---|---|
| One project's facts used in another | partitions, "read narrowly", "no blending" rule |
| Two chats editing the same files | one chat per project; check for other active sessions first |
| A map that lies | update in the same session; `check_maps.py`, optionally as a pre-commit hook |
| A memory nobody can find | `hub_check.py` errors on any file not in its `INDEX.md` |
| Private data in a public repo | standard says what is public; exporters with a leak check; noreply commit email |
| A restructure that loses files | copy, hash-verify, then Recycle Bin; never move first |
