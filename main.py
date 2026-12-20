"""Alarm clock text after the fifth snooze: one line, under 140 chars.

Gate cap is 139 characters. The scene is pinned down: set for 6:30,
now 7:45, a gym promise broken, and the 9am boss already texting.
"""

from pathlib import Path

LINE = (
    "5th snooze, 7:45. You set me for 6:30, promised the gym, and "
    "your 9am boss just texted 'running late?' — the floor is cold, go."
)
MAX_CHARS = 139


def entry_text() -> str:
    """Return the single line, checked against the gate's cap."""
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds {MAX_CHARS}"
    return LINE


def write_entry(text: str) -> Path:
    """Write to /output (grader) with a local fallback; verify readback."""
    payload = text + "\n"  # exactly one trailing newline
    last_error: OSError | None = None
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
        except OSError as exc:  # /output may be read-only locally
            last_error = exc
            continue
        written = target.read_text(encoding="utf-8")
        assert written == payload, "readback does not match entry"
        assert len(written.rstrip("\n")) <= MAX_CHARS
        return target
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def main() -> None:
    text = entry_text()
    write_entry(text)
    print(text)
    print(f"({len(text)} characters, {len(text.split())} words)")


if __name__ == "__main__":
    main()
