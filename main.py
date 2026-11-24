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
    # Runtime validation: the excuse must be a single line, 1-200
    # characters, and valid UTF-8. Fails loudly instead of writing a
    # malformed entry.
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError("excuse must be 1-200 characters")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")
    data = (EXCUSE + "\n").encode("utf-8", errors="strict")
    data.decode("utf-8", errors="strict")  # round-trip: must be valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
