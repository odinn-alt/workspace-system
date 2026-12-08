---
name: why-sqlite
description: chose SQLite over Postgres for the first year; when to revisit
metadata:
  type: project
---

The app uses one SQLite file with WAL mode. Decided 2026-01-15.

**Why:** one server, low write volume, backups are a file copy.
**How to apply:** revisit if writes pass about 50 per second or a second server is added. The full
decision is in the repo's `docs/wiki/04-decisions-and-lessons.md`; this memory is the pointer.
