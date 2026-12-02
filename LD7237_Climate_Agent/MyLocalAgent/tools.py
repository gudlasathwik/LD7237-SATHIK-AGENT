from pathlib import Path


MEMORY_FILE = Path(__file__).parent / "memory" / "notes.txt"


def add_note(note):
    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    with MEMORY_FILE.open("a", encoding="utf-8") as file:
        file.write(note + "\n")


def list_notes():
    if not MEMORY_FILE.exists():
        return []
    return [
        line.strip()
        for line in MEMORY_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
