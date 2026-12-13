"""Funniest One-Line Review of Being Human Wins."""

import os

ENTRY_LINE = (
    "Being human: great graphics, terrible battery life, and the "
    "tutorial never explains taxes or why my back hurts from "
    "sleeping. ★★★☆☆"
)
MAX_WORDS = 25


def normalize_whitespace(text):
    return " ".join(text.split())


def validate_line(line):
    line = normalize_whitespace(line)
    words = line.split()
    if not words:
        raise ValueError("entry line must not be empty")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    if len(words) > MAX_WORDS:
        raise ValueError("entry line is over the word limit")
    return line


def entry_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_entry(line):
    with open(entry_path(), "w", encoding="utf-8") as stream:
        stream.write(line + "\n")


def main():
    line = validate_line(ENTRY_LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
