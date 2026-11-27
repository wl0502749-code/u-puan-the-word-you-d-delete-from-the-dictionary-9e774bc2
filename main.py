"""The Word You'd Delete From the Dictionary.

Writes the single word this entry would erase from the dictionary
forever to /output/entry.txt -- one word, spelled correctly, with
nothing added around it.
"""

import os

WORD = "antidisestablishmentarianism"

# The sealed gate accepts UTF-8 text of 1 to 77 characters, not only
# whitespace. Refuse to write anything that would fail it.
assert WORD == WORD.strip() and len(WORD.split()) == 1
assert 1 <= len(WORD) <= 77


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
