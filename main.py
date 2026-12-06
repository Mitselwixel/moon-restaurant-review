"""One Sentence Moon Restaurant — make.fun entry.

Writes a single-sentence review of a restaurant on the Moon to
/output/entry.txt. The joke: a four-thousand-dollar tasting menu where
everything is freeze-dried, eaten through a straw in a helmet, and the
view is the only course that is not overcooked.
"""

SENTENCE = (
    "For $4,000, the crater-view tasting menu serves seven courses of "
    "freeze-dried food sipped through a straw in your helmet while Earth "
    "hangs in the window like a dinner plate you cannot reach, and the "
    "view is the only course that isn't overcooked."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the review sentence to the output file."""
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
