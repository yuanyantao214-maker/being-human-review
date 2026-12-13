"""One-line review of being human, for make.fun.

The joke: the human experience shipped like a product with
great graphics, a weak battery, and no usable tutorial.
"""

import os

REVIEW = (
    "Being human: great graphics, terrible battery life, and the "
    "tutorial never explains taxes or why my back hurts from "
    "sleeping."
)
STARS = "★★★☆☆"
MAX_WORDS = 25
OUTPUT_NAME = "entry.txt"


def build_human_line():
    """Close the product review with its star rating."""
    return f"{REVIEW} {STARS}"


def squeeze_spaces(text):
    """Return the text with every run of whitespace as one space."""
    return " ".join(text.split())


def check_human_review(line):
    """Reject an empty or over-long review of being human."""
    cleaned = squeeze_spaces(line)
    if not cleaned:
        raise ValueError("the human said nothing")
    if len(cleaned.split()) > MAX_WORDS:
        raise ValueError("the review runs past 25 words")
    if not cleaned.endswith(STARS):
        raise ValueError("the review must close with its stars")
    return cleaned


def entry_folder():
    """Where the harness expects the entry file to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def save_human_review(line):
    """Write the checked review plus a trailing newline."""
    path = os.path.join(entry_folder(), OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def review_word_count(line):
    """Words in the finished review, stars included."""
    return len(line.split())


def main():
    line = check_human_review(build_human_line())
    assert review_word_count(line) == 21
    save_human_review(line)
    print(line)


if __name__ == "__main__":
    main()
