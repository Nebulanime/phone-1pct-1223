"""Phone at 1%: The Funniest Excuse.

Deterministic, standard-library-only entry writer.
Writes the exact entry text to /output/entry.txt with no trailing newline.
"""

import os

# The joke is the format: the battery dies mid-word, so the excuse
# itself never gets to finish.
ENTRY = "I have 1% left, so choose wisely: one photo, one call, or watching me blink out mid-sentence like thi—"
LIMIT = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the bounty constraints: non-empty and within the limit."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if len(entry) > LIMIT:
        raise ValueError(f"entry exceeds {LIMIT} characters: {len(entry)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline='' prevents any platform newline translation; write()
    # adds nothing, so the file ends exactly at the final character.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
