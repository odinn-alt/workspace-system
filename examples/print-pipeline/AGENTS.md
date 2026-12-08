# Print pipeline (example): map

A two-step workspace: a 3D model goes in, a checked, sliced print file comes out. A cut-down copy
of a real resin printing setup, to show the shape.

## Steps

| Step | Folder | In | Out |
|---|---|---|---|
| 1 | [PREP/](PREP/CONTEXT.md) | a downloaded or generated model | a repaired STL at print size |
| 2 | [SLICE/](SLICE/CONTEXT.md) | the STL from step 1 | a sliced file, byte-checked, logged |

The log of every print is `LOG/print-log.jsonl`, one JSON line per print.

## Route by task

| If | Go to | Stop at |
|---|---|---|
| a new model to print | `PREP/CONTEXT.md` | the sliced file is logged as queued |
| a failed print | the log, then the step that made the file | a note on what to change |

## Rules

- Each step reads only its own `CONTEXT.md` inputs.
- A file name says what it is (`<subject>_<key-setting>`), never FINAL or FIXED. The log holds the history.
