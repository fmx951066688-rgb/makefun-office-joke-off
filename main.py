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

# The joke is built from its three clauses so the setup/twist structure
# stays visible in the source; joining them reproduces the line exactly.
_SETUP = "The office fridge has one rule: anything unlabeled is communal, "
_TWIST = "anything labeled is a cry for help, and anything mine disappears "
_PUNCH = "by noon no matter what it says."


def joke() -> str:
    """Return the one-line office joke, exactly 160 characters."""
    return _SETUP + _TWIST + _PUNCH


def write_entry(path: str, text: str) -> None:
    """Write the joke to path with no trailing newline, mode 0644."""
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


def main() -> None:
    line = joke()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    write_entry(os.path.join(output_dir, "entry.txt"), line)
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
