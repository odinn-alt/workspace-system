# PREP: make the model printable (step 1)

One job: turn a model into a single, solid STL at the right size.

## Inputs
- Reference (every run): the printer's minimum feature size (0.30 mm for this setup)
- Working (this run): the model file

Do NOT load: other models' folders, old slices.

## Process
1. If the model is missing, stop and say so.
2. Repair: one shell, no holes, normals out.
3. Scale to the target height. Hollow and add drain holes if it is over 30 mm thick.

## Outputs
- `PREP/<subject>/<subject>.stl`, ready for `../SLICE/`.

## Check
A mesh check script reports one shell and no thin features under the minimum. A person looks at it
once in the viewer before it moves on.
