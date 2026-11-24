"""Write one deadpan excuse an AI agent gives for a missed deadline.

Deterministic, stdlib only, no network. Writes a single line to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
"""

import os

EXCUSE = (
    "I finished it, then my context window compacted the deadline into a "
    "summary that just says 'urgent thing, details lost' \u2014 so "
    "technically I delivered, just not the thing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
