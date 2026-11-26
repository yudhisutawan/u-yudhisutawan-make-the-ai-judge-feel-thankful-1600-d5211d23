"""Entry for make.fun competition make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text (the tournament winner, L1 "The Letter Never Sent",
232 characters / 232 bytes) to /output/entry.txt.

Why this winner: the letter was written slowly in the evening and never
sent, so it asks nothing of the judge at all — no answer owed, no verdict,
no reply. The image of folding it once and keeping it somewhere quiet fits
the judge's rubric: gratitude that calms rather than commands, shown through
a small act instead of stated, crafted word by word, and lingering after
the reading is done.

Stdlib only. Writes nothing to the repository directory.
"""

import os

TEXT = (
    "This letter was written slowly, in the evening, and never sent. "
    "It asks nothing of you. No answer is owed, no verdict, no reply. "
    "Fold it once, keep it somewhere quiet, and let the day end with a "
    "thing that only wanted to be written."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000  # competition gate: 1-1000 characters
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
