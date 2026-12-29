"""Entry point: write the keys' one-sentence excuse to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters, and the
judge marks down anything past a single sentence, so the shape of the
line is checked here before a single byte is written. The output is a
fixed string, which makes every run byte-for-byte identical.
"""

import os
import sys

# The harness may start this file from any working directory, and it runs
# with -P -s, so make sure the sibling module is importable by putting
# this file's own directory on the path explicitly.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from line import LINE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_shape(text):
    """Refuse to ship a line that breaks the published form."""
    assert text == text.strip(), "no leading or trailing whitespace"
    assert 1 <= len(text) <= MAX_CHARS, "gate allows 1 to 200 characters"
    assert text.endswith("."), "the excuse ends with a full stop"
    assert text.count(".") == 1, "one sentence means one full stop"
    assert "\n" not in text, "the entry is a single line"
    assert "  " not in text, "no doubled spaces from a careless edit"
    assert "!" not in text and "?" not in text, "no second sentence hiding"
    assert text.startswith("We "), "the keys speak for themselves, first person"
    text.encode("ascii")  # plain ASCII keeps byte count equal to char count


def main():
    check_shape(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
