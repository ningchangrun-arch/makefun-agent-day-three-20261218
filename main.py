"""Emit a one-line status update from an agent stuck on day three."""

import os
from pathlib import Path

LINE = (
    "Day three update: the five-minute task is now 71 hours old, "
    "has spawned 14 subtasks, two checklists, and one strongly "
    "worded note to myself, but remains, technically, almost done."
)
MAX_CHARS = 180


def validate(text: str) -> str:
    """Return the trimmed line, or raise if it breaks the brief."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("status update is empty")
    if "\n" in text.strip():
        raise ValueError("status update must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"status update is {len(cleaned)} chars, limit is {MAX_CHARS}"
        )
    if cleaned[-1] not in ".!?":
        raise ValueError("status update should end with punctuation")
    return cleaned


def output_path() -> Path:
    """Use ENTRY_OUTPUT when set, otherwise the standard location."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    line = validate(LINE)
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
        saved = str(target)
    except OSError:
        saved = "(not saved; output path unavailable)"
    # Day three, and the status line is the only finished artefact.
    print(line)
    print(f"[{len(line)}/{MAX_CHARS} chars] saved to {saved}")


if __name__ == "__main__":
    main()
