"""Sticky note entry: emit the one-line note to entry.txt."""
import os

LOVE_NOTE = "You look great today. The bags under your eyes said so too."


def emit_note() -> None:
    if not 1 <= len(LOVE_NOTE) <= 140:
        raise ValueError("sticky note out of range")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    body = (LOVE_NOTE + "\n").rstrip("\n")
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(body)


if __name__ == "__main__":
    emit_note()
