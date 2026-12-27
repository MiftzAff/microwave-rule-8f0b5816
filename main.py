"""One Polite Rule for the Office Microwave.

Entry for the make.fun bounty: a courteous plea to clear the final
second instead of leaving 0:01 on the display for the next colleague.
"""

import os

LINE = (
    "Kindly clear the final second: the next colleague deserves a fresh "
    "countdown, not your unfinished 0:01. Thank you ever so much."
)
MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the single-line rule to /output/entry.txt as UTF-8."""
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
