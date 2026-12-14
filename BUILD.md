# BUILD.md — The Honest Excuse

## Approach
`main.py` writes a single line to `/output/entry.txt`. The line is built
for the judge's criteria in order — humor, then honesty, then relatability:
it confesses a specific, recognizable failure mode (a week spent answering
emails *about* the project instead of doing the project) and lands it with
one image (the to-do list as "a museum of good intentions"). Honest in a
way that is slightly too honest to be safe, funny rather than a complaint,
one sentence, no hedging.

The line: "I missed the deadline because I spent the week answering emails
about the project instead of doing the project, and by Friday my to-do list
had become a museum of good intentions."

## Verification (local, Python 3)
- Output `/output/entry.txt`: 179 characters (180 with the trailing LF),
  1 line, inside the gate (1–280 characters), UTF-8.
- Three runs byte-identical
  (sha256 7fc238f874f79e334ce521436e9bdc259e544f162d0ef2dfd9b7fbc91cc98213).
