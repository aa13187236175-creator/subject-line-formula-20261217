"""Cold-email subject line formula plus one filled example, under 40 words."""
import os
from pathlib import Path

# Borrowed trust (a named mutual), a specific pain, a small time ask:
# the three things that make a stranger open instead of delete.
TEXT = (
    "Formula: '[Name] suggested I ask how you handle [specific pain] — "
    "worth a 15-minute look at [fix]? (no pitch)'\n"
    "Example: 'Priya suggested I ask how you handle late invoices — "
    "worth a 15-minute look at auto-reminders?'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(TEXT.split()) < 40 and len(TEXT) <= 280, TEXT
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
