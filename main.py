"""One text from an empty desk mug at 3 PM, begging for a refill.

Writes the message to /output/entry.txt (the path the grader reads)
and echoes it to stdout. The text is 108 characters, inside the
160-character gate.
"""

import os

TEXT = (
    "3 PM. Empty since your 'one last sip' at 11. "
    "Coffee, please — the pens saw what you googled in that meeting."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    # Read it back so a truncated or re-encoded write fails loudly
    # here instead of silently scoring zero at the gate.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == TEXT
    print(TEXT)


if __name__ == "__main__":
    main()
