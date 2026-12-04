#!/usr/bin/env python3
"""The Router's Alibi — one funny line, the router's excuse for dropping
the connection at the worst possible moment.

Writes the line to /output/entry.txt (UTF-8, one line, <= 140 chars).
"""

import os

LINE = "I heard you tell the call 'my WiFi never drops,' so I dropped it. Someone had to humble you, and it wasn't going to be the microwave."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
