"""Write one honest deadline excuse to entry.txt.

The gate accepts UTF-8 text of 1 to 280 characters, not only
whitespace. The judge compares one-line excuses to a boss for a
missed deadline on humour first, then honesty, then relatability,
so this program validates those constraints before writing.
"""

import os

# Final excuse: the confession is small and specific (23 little
# messages cleared to "focus"), the twist is that the avoidance
# worked perfectly on everything except the one real task, and
# anyone who has tidied an inbox instead of starting will know it.
ENTRY_TEXT = (
    "Sorry it's late: at 9 I had one real task, so I cleared 23 "
    "little messages first to 'focus' — by 5 my inbox was "
    "spotless, my head was clear, and the one task was exactly "
    "where I'd left it."
)


def validate(text):
    """Refuse anything the gate or the one-line rule would reject."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be exactly one line")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry text must be 1-280 characters, got %d" % len(text)
        )
    return text


def main():
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
