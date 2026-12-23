#!/usr/bin/env python3
"""Write the Santal 33-inspired beginner perfume recipe to entry.txt.

Standard library only, no network, no input files. The output
directory comes from MAKEFUN_OUTPUT_DIR (fallback /output); any
directory this program creates is chmodded 0755 immediately, and
the output root itself is never chmodded.
"""

import os

ENTRY = """Sandalwood, Iris and Leather at the Kitchen Table (100 g)
A beginner perfume inspired by Santal 33. Check each material's supplier IFRA limit before weighing. Weigh: perfumer's alcohol 79.5 g, dipropylene glycol 1.5 g, sandalwood accord 7.0 g, cedarwood oil 3.0 g, ambroxan 2.5 g, iris accord 2.0 g, leather accord 1.3 g, cardamom oil 1.2 g, violet accord 1.0 g, papyrus accord 1.0 g. Total: 100.0 g.
1. Stir the ambroxan into the glycol with a splash of alcohol in a warm water bath until clear; never use a flame.
2. Add sandalwood, cedar, leather and papyrus; stir for 1 minute.
3. Add iris and violet, then the cardamom last; stir again.
4. Pour in the remaining alcohol, cap the bottle, and shake 30 seconds.
5. Macerate 4 weeks in a cool, dark cupboard, shaking daily in week 1, then rest 1 more week before use.
Safety: patch-test one drop on your inner elbow and wait 24 hours; do not use it if skin itches, burns or reddens. Keep away from flame, eyes and broken skin.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Create missing parents one by one; chmod each created folder
    # 0755 right away so the grader can read it while we run.
    absolute = out_dir.startswith("/")
    current = "/" if absolute else ""
    for part in out_dir.split("/"):
        if part in ("", "."):
            continue
        current = current + part if current in ("", "/") else current + "/" + part
        if not os.path.isdir(current):
            os.mkdir(current)
            os.chmod(current, 0o755)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(dest, 0o644)
    print("wrote %s (%d chars)" % (dest, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
