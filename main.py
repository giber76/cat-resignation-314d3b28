import os

LINE = "Effective immediately, I resign from this household; at my exit interview, I'll explain the 3 a.m. hallway sprints \u2014 and you won't enjoy it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
