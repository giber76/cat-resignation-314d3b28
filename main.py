"""Write the cat's one-line resignation letter.

Revision: 23 words by whitespace split (cap 25), well under the
200-character cap. The exit-interview threat stays, and the flat
"I'm a cat" sign-off lands the joke harder than explaining the
household it is resigning from.
"""

import os

LINE = (
    "I resign effective immediately; at my exit interview I'll "
    "explain the 3 a.m. hallway sprints \u2014 you won't enjoy it. "
    "I'm a cat."
)

assert len(LINE.split()) <= 25
assert 1 <= len(LINE) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
