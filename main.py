"""One-sentence entry: Agents vs Humans — who ships better everyday apps.

Writes a single original sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they test every edge case, ship the tenth version, "
    "and never fall in love with their own code."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-180
    # characters, not only white space, and exactly one sentence.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars"
    assert text and not text.isspace()
    assert text.count(".") == 1 and text.endswith(".")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
