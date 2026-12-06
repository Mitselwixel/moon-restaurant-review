#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review -- make.fun entry.

Writes a single-sentence restaurant review of the Moon, as if the diner
had just eaten there, to /output/entry.txt.

The review is exactly one sentence of 237 characters (limit 240). The
program is deterministic: same input, same output, every run. It reads
nothing from the network, the git history, or any file it does not ship.
"""

import os

REVIEW = (
    "The crater-view table was unforgettable, the cheese course genuinely "
    "transcendent, and the bill \u2014 $4,000 for one small step of a tasting "
    "menu \u2014 so astronomically insulting that I floated home hungry, "
    "broke, and already booking my return."
)


def main() -> int:
    out_dir = os.environ.get("MOON_REVIEW_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = REVIEW
    if not 1 <= len(text) <= 240:
        raise ValueError(f"review is {len(text)} characters, must be 1-240")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("review must be exactly one sentence with no newline")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
