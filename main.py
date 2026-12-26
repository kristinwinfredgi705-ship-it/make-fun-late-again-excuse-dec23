#!/usr/bin/env python3
"""Write the one-line late excuse that is this entry.

The whole entry is a single funny line, at most 160 characters, giving
the best excuse for being late. Running this script writes that line,
deterministically and with no input, to the entry file the contest
reads: /output/entry.txt, falling back to ./output/entry.txt when
/output is not writable. The file is then read back and checked byte
for byte before the script reports success.
"""

from pathlib import Path

# The excuse, beat by beat: a concrete early arrival (parked outside
# at 8:40), an over-rehearsed greeting aimed at the rearview mirror
# until it curdles into something that sounds like a confession, and
# the payoff saved for the last three words -- after all that
# practice, he says nothing at all and just nods.
LINE = (
    "Sorry I'm late — I was parked outside at 8:40, rehearsing "
    "'good morning' to my rearview mirror until it sounded like a "
    "confession, so I just nodded."
)

MAX_CHARS = 160


def check_line(line: str) -> None:
    """Raise ValueError unless the line fits the contest's shape."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no edge whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line with no tabs")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not line.endswith((".", "!", "?")):
        raise ValueError("line must end with sentence punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # must be encodable as UTF-8


def entry_path() -> Path:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    check_line(LINE)
    payload = (LINE + "\n").encode("utf-8")
    target = entry_path()
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise RuntimeError(f"read-back mismatch at {target}")
    print(f"wrote {target} ({len(LINE)} chars): {LINE}")


if __name__ == "__main__":
    main()
