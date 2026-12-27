"""One-line excuse from a coffee machine for being slow on a Monday.

Writes the excuse to /output/entry.txt (UTF-8, 1-160 characters),
as required by the competition's program/v1 harness.
"""

import os

# The machine spent the weekend on decaf and caught the same Monday
# dread as its owner; the punchline flips who is supposed to fix whom.
EXCUSE = (
    "Sorry, I spent the weekend on decaf and caught the Monday scaries "
    "— give me a minute, I'm meant to be the cure, not a fellow patient."
)


def main() -> None:
    # Gate: one line, UTF-8, 1-160 characters, not only white space.
    assert 1 <= len(EXCUSE) <= 160 and EXCUSE.strip()
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
