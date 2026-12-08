# SLICE: slice, verify, log (step 2)

One job: produce a print file whose settings are proven, not assumed.

## Inputs
- Reference (every run): the slicer profile name and its expected exposure values
- Working (this run): the STL from `../PREP/`

Do NOT load: earlier slices of other models.

## Process
1. If the STL or the profile is missing, stop and say which.
2. Slice with the named profile. Save the sliced file as `<subject>_<key-setting>`.
3. Read the exposure values back out of the file's bytes, on every layer, not only the header.
4. Append a `queued` line to `../LOG/print-log.jsonl`.

## Outputs
- The sliced file, and one new log line.

## Check
The byte check matches the profile on every normal layer, and the log line exists before the file
goes to the printer.
