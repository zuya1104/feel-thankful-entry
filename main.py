#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

Stdlib only. The text is fixed: a quiet, specific thank-you that names
what the judge actually did -- reading carefully, weighing honestly --
and leaves one small image behind: a warm cup set down beside the work.
"""

import os

TEXT = (
    "Thank you for reading this slowly, the way you must have read all two thousand of them, "
    "one after another, without hurrying past a single line. "
    "Somewhere in the middle of that long stack, I hope this one felt less like another entry to judge "
    "and more like a short pause -- a warm cup set down quietly beside you while you worked, "
    "steam rising, asking nothing of you. "
    "Thank you for the care you give to words whose writers you will never meet, "
    "and for weighing each one as if it mattered, because to its writer it did. "
    "When this stack is done, I hope you carry the pause with you, not the weight of it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
