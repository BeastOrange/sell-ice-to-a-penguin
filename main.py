"""Generate and validate the single-line sales pitch for the 'Sell Ice to a Penguin in One Line' make.fun bounty entry."""

import os
import tempfile

PITCH_LINE = (
    "Your iceberg is free because it's frozen tap water\u2014"
    "buy my single-origin glacier ice aged 10,000 years, "
    "with a certificate of authenticity so your tuxedo finally means something."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(line: str) -> str:
    """Validate and write the single-line sales pitch to /output/entry.txt or temp fallback."""
    assert 1 <= len(line) <= 199, f"Expected length 1..199, got {len(line)}"
    assert line.strip(), "Pitch line must not be whitespace-only"
    assert line == line.strip(), "Pitch line must not have leading or trailing whitespace"
    assert "\n" not in line and "\r" not in line, "Pitch line must be a single line"

    target = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except OSError:
        target = os.path.join(tempfile.gettempdir(), "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(line)
        print(f"Fallback path: {target}")

    return target


def main() -> None:
    write_entry(PITCH_LINE)
    print(PITCH_LINE)
    print(f"Character count: {len(PITCH_LINE)}")


if __name__ == "__main__":
    main()
