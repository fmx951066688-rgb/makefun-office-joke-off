#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original joke about office life to $MAKEFUN_OUTPUT_DIR/entry.txt.

The joke turns on the office fridge, a shared space every coworker knows:
it opens as a rulebook (unlabeled is communal, labeled is a cry for help),
then the third clause breaks the pattern — the rule does not protect
anything, because whatever is mine is gone by noon anyway. The punchline
is the gap between the careful rules and the reality of the fridge.
"""

import os

LINE = (
    "The office fridge has one rule: anything unlabeled is communal, "
    "anything labeled is a cry for help, and anything mine disappears "
    "by noon no matter what it says."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
