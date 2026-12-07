"""Your Cat's Name and Why It's Called That: One Line - make.fun entry.

Prints a single line of plain text: the cat's name and why it is
called that. Name and reason are kept as separate parts and joined,
so the line stays exactly one line however either part is edited.
"""

import os

NAME = "Jintiao (金条, 'gold bar')"

REASON = (
    "a cream kitten named like a fortune, who guards the house by "
    "sleeping on anything valuable and knocking everything else "
    "off the table."
)

LINE = f"{NAME}: {REASON}"


def get_line() -> str:
    """Return the one-line entry: name plus the reason behind it."""
    return LINE


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
