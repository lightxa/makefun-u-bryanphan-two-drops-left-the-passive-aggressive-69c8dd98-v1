"""Write the passive-aggressive coffee machine note to the entry file.

Logic: the note opens with impeccably polite thanks, reframes the two
drops left in the shared pot as a coffee-scented rumor rather than
"some left", and closes with a courteous request to brew more. The
self check enforces the gate: one line, at most 180 characters.
"""

from pathlib import Path

ENTRY = (
    "Thank you for sharing two drops. That's not 'some left'; "
    "that's a coffee-scented rumor. Please brew more."
)


def self_check(text: str) -> None:
    assert "\n" not in text.strip(), "entry must be one line"
    assert 1 <= len(text) <= 180, "entry must be 1 to 180 characters"
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    self_check(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
