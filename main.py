#!/usr/bin/env python3
"""One polite rule for the office microwave.

Writes the entry line to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "Dearest colleagues, kindly think twice before reheating fish: "
    "we will all be attending its second performance, and nobody bought tickets."
)


def main() -> None:
    # Honor MAKEFUN_OUTPUT_DIR when set; otherwise default to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
