#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single original two-sentence one-star review of Earth,
filed by a disappointed alien tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The gate requires 1-250 UTF-8 characters.
"""

import os

ENTRY = (
    "The hotel charged extra for a room with no gravity controls, "
    "and the local transport -- a metal box that stops every hundred "
    "metres to admit more passengers -- made me miss my return shuttle. "
    "One star; would not rebook."
)

MAX_CHARS = 250


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} gate"
        )
    sentences = [s for s in ENTRY.split(".") if s.strip()]
    if len(sentences) > 2:
        raise SystemExit(f"entry has {len(sentences)} sentences, over the 2 limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
