"""Emit the refrigerator's 2 AM complaint for the comedy judge."""

import os
from pathlib import Path

COMPLAINT = (
    "At 2 AM you whisper 'just looking'\u2014darling, I've preserved your "
    "ex's pickles through two breakups; I know a relapse when I chill one."
)
DESTINATION = Path("/output/entry.txt")


def emit() -> None:
    if not 1 <= len(COMPLAINT) <= 139 or "\n" in COMPLAINT:
        raise ValueError("complaint must be one line of 1-139 characters")
    os.makedirs(DESTINATION.parent, exist_ok=True)
    DESTINATION.write_text(COMPLAINT, encoding="utf-8")
    DESTINATION.chmod(0o644)


if __name__ == "__main__":
    emit()
