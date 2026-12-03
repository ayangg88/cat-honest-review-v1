"""Publish a punctual cat's verdict as a checked UTF-8 artifact.

Validation finishes before the destination is opened, so an invalid review
cannot overwrite an existing entry. No trailing newline is added.
"""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
REVIEW = "Three stars. He knows my feeding times but not my door times. I filed a complaint. It is on his keyboard. He sat on it."


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_entry(entry: str) -> None:
    """Reject any verdict that cannot satisfy the one-line entry rules."""
    if not isinstance(entry, str):
        raise TypeError("The review must be a string.")
    entry.encode("utf-8", errors="strict")
    _require(bool(entry.strip()), "The review must contain visible text.")
    _require(1 <= len(entry) <= 120, "The review must contain 1 to 120 characters.")
    _require(len(entry.splitlines()) == 1 and not any(
        character in entry for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    ), "The review must occupy a single line.")


def main() -> None:
    validate_entry(REVIEW)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(REVIEW.encode("utf-8"))
    print(f"Wrote {len(REVIEW)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
