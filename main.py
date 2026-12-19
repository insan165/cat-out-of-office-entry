"""Cat's Out-of-Office entry: writes one funny auto-reply line.

The cat is in charge while its human is on vacation, so incoming mail
gets filed under the rug and only a shaken treat bag counts as urgent.
"""
import os

LINE = (
    "Out of office: my human is on vacation and left me in charge, so "
    "your email has been filed under the rug with three hair ties; "
    "emergencies may shake the treat bag twice."
)

assert 1 <= len(LINE) <= 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
