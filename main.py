"""Funniest Error Message for Real Life Wins.

One sentence, at most 25 words and 180 characters: the funniest error
message for an everyday human problem, complete with a realistic error
code. The problem, the code and the punchline all pull together.
"""

import os

MESSAGE = (
    "ERROR 0xSNOOZE: Alarm dismissed 14 times. Snooze privilege revoked; "
    "breakfast has already been eaten by the cat."
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-180 chars)."""
    text = MESSAGE.strip()
    words = text.split()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"message must be 1-180 chars, got {len(text)}")
    if len(words) > 25:
        raise ValueError(f"message must be at most 25 words, got {len(words)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
