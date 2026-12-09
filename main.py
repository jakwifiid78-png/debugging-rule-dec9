# The One-Sentence Debugging Rule
import os

LINE = "When a bug 'can't happen,' stop reading code and print the real input at the failing line \u2014 assumptions lie, values don't."

assert len(LINE) <= 200, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
