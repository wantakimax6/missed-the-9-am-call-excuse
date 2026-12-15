"""One-line excuse for missing a 9 AM call.

The joke is a small family trade: the narrator gets his dad into a
9 AM call of his own, and pays for that good deed by missing his.
No alarm clock, no traffic, no oversleeping -- just unpaid tech
support, which anyone with a parent will recognise instantly.
"""

import os
from pathlib import Path

# Kept as parts so the wording can be checked piece by piece:
# the apology, the reason, and the punchline that lands the trade.
APOLOGY = "Sorry I missed our 9 AM call"
REASON = "I was helping my dad join his 9 AM call"
PUNCHLINE = "he made it, I became family IT"

ENTRY = f"{APOLOGY} — {REASON}; {PUNCHLINE}."

# The gate accepts UTF-8 text of 1 to 120 characters, not only
# white space. This entry must also stay a single line.
MIN_CHARS = 1
MAX_CHARS = 120


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it would fail the gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    # The excuse has to name the missed call to stand on its own.
    if "9 AM" not in text:
        raise ValueError("entry must mention the 9 AM call")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def output_path() -> Path:
    """Where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when set (local runs); otherwise the
    harness path /output/entry.txt is used. Never write into the
    repository, which the grader mounts read-only.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    # Read back byte-for-byte so a truncated or re-encoded write
    # fails here instead of reaching the grader as another entry.
    if path.read_bytes() != (text + "\n").encode("utf-8"):
        raise ValueError("entry.txt read-back does not match the entry")
    print(text)
    print(f"({len(text)} characters, written to {path})")


if __name__ == "__main__":
    main()
