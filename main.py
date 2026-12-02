"""Adulthood, Reviewed in One Sentence — entry writer.

Writes the one-sentence product review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets MAKEFUN_OUTPUT_DIR=/output).
Stdlib only; reads no other environment variable.
"""

import os

ENTRY = (
    "One star: listing promised freedom and cake for dinner; "
    "actual product is bills, bins, and bedtime at nine."
)


def check_gate(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-160")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, limit is 25")


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
