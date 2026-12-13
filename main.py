"""Taste of Home variant: Grandma's soto ayam, finished at the table."""

import os
from pathlib import Path

# One dish, one trick: the bright, crispy finish happens at the table,
# never in the pot, so the lime stays sharp and the shallots stay crisp.
ENTRY = (
    "Grandma's soto ayam tastes like home when lime is squeezed and "
    "crispy shallots rain at the table, never the pot, over "
    "turmeric-gold broth, chicken and glass noodles; she refills "
    "before you ask."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it is a single, non-empty line within the limit."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    return cleaned


def output_path() -> Path:
    """Prefer the harness output directory, falling back to the cwd."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        if os.access(preferred, os.W_OK):
            return preferred / "entry.txt"
    except OSError:
        pass
    return Path("./entry.txt")


def main() -> None:
    line = validate(ENTRY)
    target = output_path()
    target.write_text(line, encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
