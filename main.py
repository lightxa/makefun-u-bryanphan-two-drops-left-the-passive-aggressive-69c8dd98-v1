#!/usr/bin/env python3
"""Passive aggressive coffee machine note: two drops left.

The note opens with gratitude, quotes the offender's own excuse back at
them, demotes the remaining coffee to a rumor, and closes with the only
acceptable remedy. One line, well under the 180 character gate.
"""

ENTRY = (
    "Thank you for sharing two drops. That's not 'some left'; "
    "that's a coffee-scented rumor. Please brew more."
)


def self_check(entry):
    """Guard the gate: one line, at most 180 characters, key beats intact."""
    assert entry == entry.strip(), "no leading or trailing whitespace"
    assert "\n" not in entry, "entry must stay on one line"
    assert 0 < len(entry) <= 180, "entry must fit the 180 character gate"
    for beat in ("two drops", "some left", "coffee-scented rumor",
                 "Please brew more"):
        assert beat in entry, f"missing beat: {beat}"


def write_entry(entry):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(entry + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main():
    self_check(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
