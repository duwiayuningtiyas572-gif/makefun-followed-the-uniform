"""Write the Late to Work entry to the configured output directory."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: too proud to ask, I followed a stranger in our "
    "uniform six blocks to Marco's wedding; I'm in 200 photos. Forever."
)


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, rejecting anything outside 1-140 chars."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(
            f"Entry must be between 1 and 140 characters; got {len(entry)}."
        )
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
