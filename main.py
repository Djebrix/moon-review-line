"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's voice, to entry.txt.
Stdlib only, deterministic.
"""

import os

LINE = (
    "Four billion years I pulled your tides and lit your nights; "
    "you looked up once, planted a flag, and left me on read."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
