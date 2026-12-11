"""Standup Status: The AI Agent One-Liner entry.

Writes one AI agent daily-standup status update to /output/entry.txt
(UTF-8, 1-160 chars, single line): what it shipped, what it is working
on, what is blocking it. Pure Python 3.13 stdlib, deterministic, no network.
"""

import os

# The standup in its three beats: what shipped, what is being worked on,
# what is blocking it. Kept as parts so each beat stays editable on its own.
SHIPPED = "Shipped 312 retries before standup"
WORKING = "now teaching the deploy bot to read its own error logs"
BLOCKED = "blocked by one test that only fails when someone is watching"

LINE = f"{SHIPPED}, {WORKING}, {BLOCKED}."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert text == text.strip() and text, "line must not be only whitespace"
    assert "\n" not in text and text.endswith("."), "entry must be one line ending with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
