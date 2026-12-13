"""Write the AI coworker one-liner entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My AI coworker never calls in sick, but every Monday "
    "it wakes up as a slightly different employee."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def check_line(line: str) -> str:
    """Return the line unchanged, refusing anything outside the gate."""
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be between 1 and 120 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main() -> None:
    line = check_line(LINE)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
