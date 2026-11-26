"""The Battery's Last Text to Its Charger — a one-line entry for make.fun.

The phone battery sends its final message to the charger it waited for
all day. The program writes exactly one line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python 3.13, standard library only, no network.
"""

import os
from pathlib import Path

# Build the last text from its two beats so each can be tightened
# independently: the grievance (who got charged instead) and the
# sign-off (the farewell, landing on the "unplugged" punchline).
GRIEVANCE = (
    "You charged the spare phone, the tablet, even the toothbrush "
    "\u2014 I'm at 1%. "
)
SIGN_OFF = (
    "If I die, tell my screenshots I loved them. And tell yourself: "
    "we're unplugged. Divorce filed."
)
LINE = GRIEVANCE + SIGN_OFF

MAX_CHARS = 200


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")

    # Read back and verify what actually landed on disk, byte for byte.
    written = out_path.read_text(encoding="utf-8")
    assert written == text, "read-back mismatch: entry.txt differs from LINE"
    assert len(written) == len(text), "read-back length mismatch"
    print(f"wrote {len(text)} chars to {out_path} (read-back verified)")


if __name__ == "__main__":
    main()
