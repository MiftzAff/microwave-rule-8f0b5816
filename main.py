"""Writes the one polite microwave rule to /output/entry.txt.

Picked from 35 variants judged pairwise on the published criteria:
on-subject, funny, ultra-polite, recognisably true of shared
microwaves (the abandoned 0:01), and punchy enough for a taped sign.
"""

import os

LINE = "Kindly clear the final second: the next colleague deserves a fresh countdown, not your unfinished 0:01. Thank you ever so much."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
