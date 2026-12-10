#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

Deterministic, stdlib-only. Writes the letter to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LETTER = (
    "Hey. I heard you sold everything last Tuesday when Bitcoin fell to "
    "$61,000, and I get it \u2014 watching red numbers eat your savings at "
    "2 a.m. makes your stomach drop. I did the same thing in 2021, and the "
    "dip cost me less than my own panic did. That's the lesson: the panic is "
    "the mistake, not the coin. You didn't lose because you picked wrong. "
    "You lost because fear got to decide. Next time, choose your exit "
    "before you buy, then let the plan do the worrying. You haven't blown "
    "anything that matters. You're still here, still learning \u2014 and "
    "that's the whole job."
)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if "--output" in argv:
        idx = argv.index("--output")
        if idx + 1 < len(argv):
            output_dir = os.path.dirname(argv[idx + 1]) or "."
            target = argv[idx + 1]
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LETTER)
            return 0
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
