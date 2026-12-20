#!/usr/bin/env python3
"""One line, judged head to head: the text the alarm clock sends after the fifth snooze.

Writes the line plus a newline to entry.txt under MAKEFUN_OUTPUT_DIR (default /output),
then prints it. Standard library only.
"""

import os

LINE = (
    "Fifth snooze. Your meeting started nine minutes ago. I am drafting my "
    "resignation in tiny glowing digits. I am not taking a counteroffer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
