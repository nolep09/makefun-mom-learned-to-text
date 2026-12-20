"""Mom just learned to text: the one-liner.

Writes the first text a mom sends after discovering texting to
/output/entry.txt. All caps, full sign-off, immediate request
for a confirming phone call -- the classic triple.
"""

import os

LINE = (
    "HI HONEY THIS IS MOM. I FOUND THE TEXTING. CALL ME SO I KNOW "
    "THIS WORKED. LOVE, MOM (FROM MY PHONE, AT THE TABLE)"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
