# Global rules (every chat, every folder)

This is the file at `~/.claude/CLAUDE.md`. Claude Code reads it in every session, in every
folder. It is short on purpose: it says where things live and how to work, and points to the
files that hold the details. Replace "the owner" with your name.

## Memory hub

All memory lives in one hub, `~/.claude/hub/`, split into one folder per project. The router is
`hub/MEMORY.md`. Each project's own memory folder is a link (junction or symlink) to the hub, so
every path leads to the same place.

1. **Pick the project.** At the start of a chat, work out which partition the request belongs to
   from the owner's words, not from the folder the chat was opened in. If it is unclear, ask.
2. **Read narrowly.** Read `_global/INDEX.md` and that one partition's `INDEX.md`, then only the
   memories relevant to the request. Do not read other partitions.
3. **Write to the right place.** Save new memories into the partition they belong to and add a
   line to that partition's `INDEX.md`. Never write memory files to the hub root. A fact goes in
   `_global` only if it applies to every project. A new project gets a folder, an `INDEX.md` and a
   row in the router table.
4. **No blending.** Do not carry facts, names or decisions from one project into another. A
   `[[link]]` across partitions is allowed only when the two projects really connect.
5. **Pull from other partitions only on request.** When the owner says "pull X from the other
   project", read that partition, say where each fact came from, and save into the current
   partition only what belongs there.

## One chat, one worker

- Do not start or hand work to other sessions unless the owner asks in words.
- Do not run background agents or parallel workflows unless asked. One read-only search agent in
  the foreground is fine.
- Before editing a project, check whether another chat is working on it. If one is, say so and
  wait. Two chats editing the same files is how work gets lost.

## Project maps: keep them true

Every project folder has an `AGENTS.md` map at its root (`CLAUDE.md` there is the one line
`@AGENTS.md`), and each workspace folder has a `CONTEXT.md` (Inputs, Process, Outputs, Check).

1. **Start there.** Read the project's `AGENTS.md` first, then the `CONTEXT.md` of the folder
   you are working in.
2. **Update in the same session.** If you add, move, rename or retire a folder, a key file, a
   script path, a port, a scheduled task or a rule, update the map that describes it before the
   session ends. A wrong map is worse than none.
3. **One home per fact.** A rule or setting lives in one file. Maps point to it, never copy it.
4. **New project or folder:** give it an `AGENTS.md` (under about 60 lines) and `CLAUDE.md`.
   Code repos get a map only, never stage folders.

## Repos and docs

1. **Every project repo** has README, AGENTS.md, CLAUDE.md, `.gitignore`, the six-page wiki in
   `docs/wiki/`, `docs/walkthrough.md` (build from zero, with a check after each step) and a
   monthly worklog in `docs/worklog/YYYY-MM.md`. A new project gets all of them on day one
   (`tools/new_project.py`).
2. **End every working session with a worklog entry** (Done, Tested, Shipped, Open).
3. **Docs changes go by pull request.** Pushes to anything live or public wait for the owner's word.
4. **Public repos carry nothing private**: no IP addresses, keys, account ids, emails, client
   names or real money figures, in files or in history. Commit with the GitHub noreply email.
5. **New repo:** add it to the catalog of repos and regenerate its metrics page.

## How to report

Lead every progress reply with a status list: built and shipped, built but not shipped, not
started. Never call something fixed until it was tested and is live.
