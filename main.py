#!/usr/bin/env python3
"""The Router's Alibi — one funny line, the router's excuse for dropping
the connection at the worst possible moment.

Writes the line to /output/entry.txt (UTF-8, one line, <= 140 chars).
"""

import os

LINE = "You bragged on the call, 'my WiFi never drops,' so I dropped it. Someone had to humble you, and it wasn't going to be the microwave."


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry line must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
