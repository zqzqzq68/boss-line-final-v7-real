"""One line to your boss you'd never send.

The entry is a single sentence built around one exact, recognisable
moment: the 2:13am "quick q", the deck renamed final_v7_REAL, slide 9
presented as the boss's own insight at 9am, and the whole thing
relabelled as teamwork afterwards. Specific beats generic.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200

LINE = (
    "You pinged 'quick q' at 2:13am, renamed my deck final_v7_REAL, "
    "presented slide 9 as your insight at 9am, then called it "
    "teamwork \u2014 I made it, you just changed the filename and "
    "the author."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    """Write the validated line to /output/entry.txt as UTF-8."""
    text = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
