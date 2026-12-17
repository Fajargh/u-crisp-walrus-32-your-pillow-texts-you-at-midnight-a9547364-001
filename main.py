"""Your Pillow Texts You at Midnight.

Writes one short funny line (<=140 characters, ending with a period)
to /output/entry.txt: the midnight text from the pillow itself.
The voice is deliberately specific to a pillow: the cool side, the
drool, and being flipped over in the night.
"""

import os

# Revised line: "u up?" sets the midnight-text frame instantly, then
# the cool side / drool / flipping beats could only come from a pillow,
# and the closing period snaps the relationship punchline shut.
ENTRY = (
    "u up? It's the cool side — your drool just made us official, "
    "so stop flipping me like we're casual."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert text.endswith(".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
