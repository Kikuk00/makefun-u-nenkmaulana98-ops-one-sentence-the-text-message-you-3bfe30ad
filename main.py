"""The unsent text, kept to exactly one sentence.

Specificity carries it: 40 minutes in a hospital car park, two coffees
going cold, a rehearsed forgiveness never delivered, and a small lie
about traffic remembered every Sunday for 6 years. Writes the single
sentence deterministically to $MAKEFUN_OUTPUT_DIR/entry.txt, or
/output/entry.txt when unset.
"""

import os
from pathlib import Path

TEXT = "dad, I sat in the hospital car park for 40 minutes with two coffees going cold, rehearsing how to say I forgave you, then drove home, told mum the traffic was bad, and I've thought about that lie every Sunday for 6 years."


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        path = Path(target)
        if path.suffix != ".txt":
            path = path / "entry.txt"
    else:
        path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
