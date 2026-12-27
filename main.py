"""One Polite Rule for the Office Microwave.

Entry for the make.fun bounty: an ultra-polite plea about reheating
fish, the shared-microwave crime every office recognises. Push v2
after blind1: a specific, sign-punchy image replaces the generic
timer plea.
"""

import os

LINE = (
    "Dearest colleagues, kindly think twice before reheating fish: "
    "we will all be attending its second performance, and nobody "
    "bought tickets."
)
MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the single-line rule to /output/entry.txt as UTF-8."""
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
