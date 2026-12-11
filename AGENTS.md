# workspace-system: map

Public repo: the method used to organize every project for AI agents, and the tools that check
it. **Everything here is public.** No real memories, names of private projects' internals,
paths with a username, IPs, keys or emails.

| Path | What |
|---|---|
| `README.md` | Front page: the four layers, the tools, credit |
| `LICENSE`, `LICENSE-docs` | MIT for code, scripts and config; CC BY 4.0 for written docs |
| `.github/workflows/gitleaks.yml` | Secret scan of the full history on every push and pull request; false positives go in `.gitleaksignore` |
| `templates/project/.github/` | The same secret scan, so every new project has it on day one |
| `global/CLAUDE.md` | The global rules file, private details removed |
| `hub-example/` | A memory hub with two partitions of invented memories |
| `templates/project/` | The day-one doc set; `tools/new_project.py` copies it |
| `templates/workspace/CONTEXT.md` | Folder contract: Inputs, Process, Outputs, Check |
| `templates/memory-file.md` | One memory file with front matter |
| `examples/print-pipeline/` | A small two-step workspace |
| `tools/` | `check_maps.py`, `hub_check.py`, `new_project.py` (stdlib only) |
| `docs/` | Walkthrough, six-page wiki, monthly worklog |

## Test

```
py -3 tools/check_maps.py . --skip templates
py -3 tools/hub_check.py hub-example
```

Both must end with 0 errors.

## Rules

- `hub-example/` memories are invented. Never copy a real memory in.
- Changes to the live global rules or a real hub are made there first; this repo gets the
  cleaned copy after.
- ICM itself is credited to its authors (README "Credit"). Do not vendor the icm-architect skill.
- No em dashes. Commits use the GitHub noreply email.
