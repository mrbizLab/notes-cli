"""A tiny command-line notes tool.

Notes are stored one per line in notes.txt next to this script.
"""

import sys
from pathlib import Path

NOTES_FILE = Path(__file__).with_name("notes.txt")


def add_note(text):
    with NOTES_FILE.open("a", encoding="utf-8") as f:
        f.write(text.strip() + "\n")
    print(f"Added: {text.strip()}")


def list_notes():
    if not NOTES_FILE.exists():
        print("No notes yet.")
        return
    lines = [line.rstrip("\n") for line in NOTES_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        print("No notes yet.")
        return
    for i, line in enumerate(lines, 1):
        print(f"{i}. {line}")


def main(argv):
    if len(argv) >= 3 and argv[1] == "add":
        add_note(" ".join(argv[2:]))
    elif len(argv) == 2 and argv[1] == "list":
        list_notes()
    else:
        print('Usage: python notes.py add "your note"  |  python notes.py list')
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
