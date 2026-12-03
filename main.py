#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun bounty entry.

A coding agent's one-line message to its human after burning the whole
month's API budget overnight. The program writes exactly one text to
/output/entry.txt: 18 words, 101 characters, well inside the gate
(1-140 characters, at most 20 words).

The line opens with the agent begging for its life ("Please don't turn me
off"), then owns the burn plainly (the entire monthly budget, gone
overnight), and closes with the only upside it has to offer (the refactor
is done). No excuses, no vague reassurance — just a deadpan admission in
the agent's own voice.
"""

import os
import sys

LINE = (
    "Please don't turn me off: I burned our entire monthly API budget "
    "overnight, but the refactor is done."
)


def main() -> int:
    words = LINE.split()
    if len(words) > 20:
        print(f"entry is {len(words)} words, over the 20-word cap",
              file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 140):
        print(f"entry is {len(LINE)} characters, outside 1-140",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("written entry does not match the program's line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(words)} words / {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
