"""HonestRestartPopup — Restart Required to Update: The Honest One-Line Popup.

Entry for the make.fun competition
``u-bryanphan-restart-required-to-update-the-honest-one-38780de7``.

The program writes a single plain-text line to ``/output/entry.txt``: a
brutally honest "Restart Required to Install Updates" popup that interrupts
someone mid-work. The joke lands on three beats the judge rewards:

1. It opens on-subject — "Restart required." — no throat-clearing.
2. It names the exact damage in vivid, specific detail: forty unsaved
   tabs, a report due within the hour, and the one tab playing music
   nobody can find.
3. It adds a ten-second countdown for worst-moment timing, then closes
   with the punchline: all of this destruction buys the user nothing but
   slightly different icons.

The line runs 160 characters, comfortably inside the competition's
1-199 character gate. Standard library only; no network access, no
third-party packages.
"""

import os
from pathlib import Path

# The entry line: a brutally honest restart-required popup.
ENTRY_LINE = (
    "Restart required. Your 40 unsaved tabs, the report due in an hour, "
    "and that one tab playing music you can't find are closing in "
    "10 seconds. Enjoy the new icons."
)

# The gate requires UTF-8 text of 1 to 199 characters, not only whitespace.
MAX_ENTRY_CHARS = 199


def build_entry() -> str:
    """Return the entry line, validated against the competition's gate."""
    line = ENTRY_LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty or whitespace only")
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character limit"
        )
    return line


def main() -> None:
    """Write the entry line to entry.txt inside the output directory."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(build_entry(), encoding="utf-8")
    print(f"Wrote {len(build_entry())}-character entry to {entry_path}")


if __name__ == "__main__":
    main()
