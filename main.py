"""Write a cat's honest review to the bounty's output file.

Validate before creating output, then preserve the exact UTF-8 bytes without
adding a trailing newline so the single-line entry stays submission-ready.
"""

from pathlib import Path


REVIEW = "Three stars. He knows my feeding times but not my door times. I filed a complaint. It is on his keyboard. He sat on it."


def validate_entry(entry: str) -> None:
    """Reject entries that fail the text, encoding, or length requirements."""
    if not isinstance(entry, str):
        raise TypeError("Entry must be a string")
    entry.encode("utf-8", errors="strict")
    if not entry.strip():
        raise ValueError("Entry must not be blank")
    if not 1 <= len(entry) <= 120:
        raise ValueError("Entry must contain 1 to 120 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line")


def main() -> None:
    validate_entry(REVIEW)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(REVIEW.encode("utf-8"))
    print(f"{len(REVIEW)} characters")


if __name__ == "__main__":
    main()
