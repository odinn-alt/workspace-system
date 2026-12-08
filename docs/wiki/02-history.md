# History

Newest first.

| Date | Change | Why |
|---|---|---|
| 2026-12-08 | This repo published, with `check_maps.py`, `hub_check.py` and `new_project.py` | The rules existed only as prose; drift was found by accident. Now a script finds it |
| 2026-12-08 | Repo docs standard: six-page wiki, walkthrough, monthly worklog in every repo; added to the global rules | Each repo should explain itself to the next person, not only to the agent |
| 2026-12-08 | "Project maps" rule added to the global rules: read the map first, update it in the same session | Maps written once and never updated were going stale |
| 2026-12-08 | ICM rolled out to every project: job search first as a pilot, then growth, Roblox docs, 3D printing, the trading tool (map only), the code repos and the homelab | Each project needed to be self-describing so any chat could start from the files |
| 2026-11-02 | Memory hub: all per-folder memory merged into one hub with a partition per project; each folder's memory became a junction to it | Memory depended on which folder a chat was opened in, and facts were copied between projects |
| Before 2026-11 | Claude Code's default: a separate memory folder per working folder | |

## The pilot

The job search folder was the first restructure. It had two overlapping folders (resumes and
applications) and files named by date. It became a record library: one folder per application
with a small `CONTEXT.md` (front matter with status), a shared folder for rules and master
resumes, a template for a new application and an index script. That shape, inventory first, a
written migration map, approval, then copy and hash-check before deleting anything, became the
process for every later project.
