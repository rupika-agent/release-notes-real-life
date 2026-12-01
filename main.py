"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line for an everyday habit
(the morning alarm that never stands a chance against the bed)
to /output/entry.txt. Gate: UTF-8, 1-160 characters, single line.
"""

import os

ENTRY = (
    "v2.1.0: Fixed alarm snoozed 9 times before 7 a.m. "
    "Root cause: bed too comfortable. Status: won't fix."
)


def main():
    # Gate self-check: the entry must be 1-160 chars, one line, not blank.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        # No trailing newline: the gate counts characters, so the file
        # holds exactly the entry line and nothing else.
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
