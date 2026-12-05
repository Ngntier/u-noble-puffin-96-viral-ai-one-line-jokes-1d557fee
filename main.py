"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke to entry.txt inside the
directory given by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os


JOKE = (
    "I asked my AI to summarize my week and it just sent back "
    "my search history with the subject line 'concerning'."
)


def target_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_joke(text):
    """Gate: the entry must be one line of 1-280 characters."""
    assert 1 <= len(text) <= 280, "joke must be 1-280 characters"
    assert "\n" not in text and "\r" not in text, "joke must be a single line"
    return text


def main():
    path = target_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check_joke(JOKE) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
