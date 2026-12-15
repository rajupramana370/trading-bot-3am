#!/usr/bin/env python3
"""Write the 3 AM status line of a trading bot that is losing quietly.

The joke has to survive being read half asleep, so the program treats
the line like a real overnight alert: it checks the timestamp, the
loss figure, and the length before anything reaches disk.
"""

from pathlib import Path


# A real ping first, a confession second: the bot has rebranded the
# loss, tucked the chart in like a child, and outsourced its panic
# to the human's alarm clock.
LINE = (
    "3:11 AM: coin -19%; I renamed the loss 'long-term', tucked "
    "the chart in, and scheduled my panic for your alarm. Sleep tight."
)

LIMIT = 140
PLACEHOLDERS = ("todo", "placeholder", "lorem ipsum", "your text here")


def validate(line: str) -> None:
    """Refuse anything that is not one scannable overnight alert."""
    if not isinstance(line, str):
        raise TypeError("the status line must be text")
    if not line.strip():
        raise ValueError("the status line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the status line must be exactly one line")
    if line != line.strip():
        raise ValueError("the status line must not carry stray outer spaces")
    if "  " in line or "\t" in line:
        raise ValueError("the status line must use single spaces, no tabs")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"the status line is {len(line)} characters; limit is {LIMIT}")
    lowered = line.lower()
    for marker in PLACEHOLDERS:
        if marker in lowered:
            raise ValueError(f"the status line still contains a placeholder: {marker}")
    # The scene is the whole point: an hour in the small hours and a
    # position that is plainly underwater, or it is just a joke with
    # trading words taped on.
    if "3:" not in line or "AM" not in line:
        raise ValueError("the status line must be timestamped in the 3 AM hour")
    if "-19%" not in line:
        raise ValueError("the status line must admit the loss figure")
    # The closing beat is the bot protecting the human's sleep, so
    # both halves of it have to survive any future edit of the line.
    if "panic" not in lowered or "alarm" not in lowered:
        raise ValueError("the status line must keep its panic-for-the-alarm beat")
    if line[-1] not in ".!?":
        raise ValueError("the status line must end with sentence punctuation")
    if line[-2] in ".!?":
        raise ValueError("the status line must not end with doubled punctuation")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8


def output_path() -> Path:
    """Prefer /output/entry.txt, falling back to ./output/entry.txt."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        probe = preferred.parent / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return preferred
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    validate(LINE)
    target = output_path()
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)

    # Re-read and verify byte-for-byte: what the judge opens must be
    # exactly the line that passed validation, newline included.
    written = target.read_bytes()
    if written != payload:
        raise RuntimeError(f"verification failed: {target} does not match the line")

    print(LINE)
    print(f"{len(LINE)} characters -> {target}")


if __name__ == "__main__":
    main()
