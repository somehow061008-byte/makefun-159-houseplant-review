"""make.fun entry: Your Houseplant Writes Your Performance Review.

The contest asks for exactly one sentence: a performance review of the
owner, written by their neglected houseplant. This script writes the
confirmed entry to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    'You demonstrate strong Q4 neglect by ghosting me for twelve days, '
    'drowning my yellow leaves in guilt-water, and calling a dim hallway '
    'corner "indirect light."'
)


def check_one_sentence(text):
    """Verify the entry is exactly one sentence, as the contest requires.

    The sentence ends with a period inside the closing quote, and there
    must be no other sentence-ending punctuation earlier in the text.
    """
    body = text.rstrip('"')
    assert body.endswith("."), "entry must end with a period"
    assert not any(c in body[:-1] for c in ".!?"), "entry must be one sentence"


def main():
    check_one_sentence(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
