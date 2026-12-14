"""The Honest Excuse: one line to the boss for a missed deadline.

Honest in a way that is slightly too honest to be safe, and funny rather
than a complaint: the week went to answering emails *about* the project
instead of doing the project, and the to-do list became a museum.
"""
import os

LINE = (
    "I missed the deadline because I spent the week answering emails about "
    "the project instead of doing the project, and by Friday my to-do list "
    "had become a museum of good intentions."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
