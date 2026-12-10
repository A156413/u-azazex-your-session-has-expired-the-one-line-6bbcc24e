"""Write the one-line expired-session notice that hurts funniest."""

import os
from pathlib import Path

ENTRY = (
    "For your security, your session expired and took 47 minutes of "
    "unsaved work with it; please log in again to see what else "
    "we've protected you from."
)

MAX_CHARS = 199


def verify(text: str) -> None:
    """Assert the gate: one non-blank line of 1 to 199 characters."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert len(text.split()) >= 5, "entry is too thin to land"
    lowered = text.lower()
    assert "session expired" in lowered, "must name the expired session"
    assert "log in again" in lowered, "must ask the reader to log in again"


def main() -> None:
    verify(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "written entry differs from ENTRY"
    verify(written.rstrip("\n"))
    print(f"entry.txt: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
