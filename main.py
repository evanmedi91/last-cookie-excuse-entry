"""A one-line excuse for eating the last Christmas cookie.

Family-friendly heroism: Santa is watching his waistline, so the last
cookie was eaten for both of us.
"""

import os

ENTRY = (
    "Santa said he was watching his waistline, so I heroically ate "
    "the last Christmas cookie for both of us."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # Exactly one trailing newline, whatever ENTRY ends with.
        fh.write(ENTRY.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()
