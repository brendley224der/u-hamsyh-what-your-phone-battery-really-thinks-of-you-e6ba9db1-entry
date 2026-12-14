"""What Your Phone Battery Really Thinks of You Wins — make.fun entry.

Pure Python standard library. Writes one line (14 words, 89 characters)
in the voice of a phone battery at 3% to /output/entry.txt. Fully
deterministic: the same line on every run, no randomness, no network,
no input files.

The line was picked from the candidates in DRAFTS.md: one specific
ordinary-week detail (the dead power bank packed as the backup plan)
carries the whole verdict, and the two percentages resolve into one
deadpan image in the final three words.
"""

import os

LINE = (
    "3% for me, 0% for your power bank: congratulations, "
    "you packed two decorative rectangles."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One sentence, at most 25 words, inside the 1-200 character output
    gate — if a future edit breaks any of these, fail loudly instead
    of silently entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "line must be one line"
    assert len(line.split()) <= 25, "line must be at most 25 words"
    assert line.endswith(".") and line.count(".") == 1, "one sentence only"
    assert 1 <= len(line.encode("utf-8")) <= 200, "must fit the gate"
    # Revision after running the entry: keep both percentages and the
    # closing image, the three anchors the joke is built on.
    for anchor in ("3%", "0%", "two decorative rectangles"):
        assert anchor in line, f"keep the {anchor} anchor"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
