"""Entry for make.fun bounty: Funniest One-Line Excuse: A 400-Line Config
File to Print Hello World.

Writes one line - an AI agent's excuse for the 400-line config file - to
/output/entry.txt. Gate: UTF-8 text, 1 to 300 characters, single line.
"""

import os

LINE = (
    "Hello world might not say hello back, so my 400-line config includes "
    "three retries, a rollback plan, and a YAML field for who to blame."
)


def main():
    assert "\n" not in LINE, "gate: single line"
    assert 1 <= len(LINE) <= 300, f"gate: 1-300 chars, got {len(LINE)}"
    assert "config" in LINE.lower() and "hello world" in LINE.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"[{len(LINE)} chars]")


if __name__ == "__main__":
    main()
