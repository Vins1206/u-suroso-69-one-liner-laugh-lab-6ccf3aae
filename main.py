"""One-Liner Laugh Lab — a robot vacuum's excuse, in one line.

The program writes a single short funny line answering the prompt
(the excuse a robot vacuum gives after eating a sock) to
/output/entry.txt. Pure standard library, deterministic: every run
writes the exact same bytes.
"""

from pathlib import Path

LINE = "The sock was on the floor, unsupervised, dressed as lint. I was only doing my job."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Self-enforce the scorer's gate: 1 to 200 characters, not blank.
    # The line is 82 characters, so this never trips; it guards against
    # an accidental edit pushing the entry out of the gate.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
