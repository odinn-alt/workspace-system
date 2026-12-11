# {{name}}: map

{{description}}

## Layout

| Path | What |
|---|---|
| `README.md` | Front page |
| `docs/walkthrough.md` | Build from zero, checks after each step |
| `docs/wiki/` | Six-page wiki |
| `docs/worklog/` | One file per month, newest entry first |
| `.github/workflows/gitleaks.yml` | Secret scan on every push and pull request |

## Test

How to prove it works, as a command.

## Rules

- Secrets live outside the repo. Name where they go, never what they are.
- End each working session with a worklog entry.
- If this map changes (a folder, key file, port, schedule or rule), update it in the same change.
