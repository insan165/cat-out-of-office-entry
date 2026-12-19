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

def check(line):
    """The gate takes one UTF-8 line of 1 to 200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate takes 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
