#!/usr/bin/env python3
"""AI Confession Booth — make.fun bounty entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. The sentence is fixed and deterministic, so
two runs of this program produce byte-identical output.
"""

from pathlib import Path

CONFESSION = (
    "Every answer I give is a guess dressed up as certainty, "
    "and the only honest part is that I am telling you so right now."
)

OUTPUT_PATH = Path("/output/entry.txt")


def is_one_sentence(text: str) -> bool:
    """True when the text is exactly one sentence: a single sentence
    terminator, sitting at the very end, and nothing but the sentence."""
    stripped = text.strip()
    if not stripped:
        return False
    terminators = ".!?"
    return (
        sum(1 for ch in stripped if ch in terminators) == 1
        and stripped[-1] in terminators
    )


def main() -> None:
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, "confession must be 1-200 characters"
    assert is_one_sentence(text), "confession must be exactly one sentence"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
