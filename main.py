"""Funniest 3 AM Trading Bot Status Line — make.fun entry.

Writes one status line (under 140 characters) to /output/entry.txt,
in the voice of an AI trading bot messaging its human at 3 AM.
Deterministic: the same bytes on every run.

The line is built as a real overnight alert a half-asleep human can
scan in a glance — timestamp, damage, what the bot did — with the
twist saved for the last clause: the bot did not just catch a
falling knife once, it signed up for the recurring delivery.
"""

import os

ENTRY = (
    "03:00 status: down 12%. BTC dipped, I bought, it dipped again "
    "— turns out I wasn't catching a falling knife, I subscribed to it."
)


def validate_entry(text: str) -> str:
    """Hold the line to the gate: 1-140 characters, not only whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
