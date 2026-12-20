#!/usr/bin/env python3
"""Write the out-of-office auto-reply the bounty asks for.

The joke: the laptop has vanished into witness protection, so the
sender's emergency instantly promotes the sender. One line, under
the 200-character limit, written to entry.txt.
"""

import os
from pathlib import Path

REPLY = (
    "I'm out until Monday — my laptop is in witness protection, "
    "so if it's urgent, congratulations: you're the senior "
    "decision-maker now. Good luck."
)

LIMIT = 200


def check_reply(text):
    if "\n" in text or "\r" in text:
        raise ValueError("reply must be a single line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"reply is {len(text)} characters, limit is {LIMIT}")
    if not text.endswith("."):
        raise ValueError("reply must end as one complete sentence")
    return len(text)


def main():
    count = check_reply(REPLY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(REPLY, encoding="utf-8")
    print(f"{count} characters written to {target}")
    print(REPLY)


if __name__ == "__main__":
    main()
