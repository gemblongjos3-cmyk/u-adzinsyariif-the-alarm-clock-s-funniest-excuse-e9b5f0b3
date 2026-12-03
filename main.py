"""Entry for make.fun's "The Alarm Clock's Funniest Excuse" bounty.

The line wins because it is the clock defending itself: it rang, the owner
hit it, and the blame is thrown back in two short sentences. It reads exactly
like a clock with a personality, inside the 100-character cap.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """I rang. You hit me. We both know who the real villain is here."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
