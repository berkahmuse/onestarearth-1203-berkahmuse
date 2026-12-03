#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — entry program.

Writes one fixed two-sentence review (228 characters) to
/output/entry.txt. The grievance is human sleep biology, logged by a
disappointed alien tourist as a faulty hotel amenity.

Deterministic by construction: no input, no network, no randomness,
so every run produces byte-identical output.
"""

from pathlib import Path

REVIEW = (
    "The hotel's 'sleep' amenity required switching my brain off for "
    "eight hours, lying flat in darkness while my body twitched "
    "through mandatory dream simulations. One star: stunning views, "
    "but no guest should need nightly downtime."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-250 chars, not blank,
    and no more than two sentences."""
    if not text.strip():
        raise ValueError("review is empty or only whitespace")
    if not 1 <= len(text) <= 250:
        raise ValueError(f"review is {len(text)} chars, outside 1-250")
    sentences = [part for part in text.split(". ") if part.strip()]
    if len(sentences) > 2:
        raise ValueError(f"review has {len(sentences)} sentences, max 2")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(REVIEW)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
