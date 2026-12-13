#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes a single home recipe line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
import sys

# The whole entry: a named dish, sensory detail you can almost smell,
# one timed trick, and the family verdict if you get it wrong.
LINE = (
    "Mum's tomato-egg noodles: jammy scarlet tomatoes and silky egg ribbons "
    "over springy noodles, steaming with garlic and sesame — fold the eggs "
    "back for ten seconds, or Dad reclassifies it as soup."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # The gate reads UTF-8 text; make sure the line round-trips cleanly
    # (the em dash is multi-byte) before anything is written.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must round-trip as UTF-8")
    # The dry punchline needs its full stop to land.
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # On-topic sanity check: dish, trick timing, and punchline all present.
    lowered = line.lower()
    for keyword in ("tomato-egg noodles", "ten seconds", "soup"):
        if keyword not in lowered:
            raise ValueError(f"entry is off-topic: missing {keyword!r}")


def main() -> int:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = entry_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, entry_path)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
