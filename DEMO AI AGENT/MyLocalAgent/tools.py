from datetime import datetime
from pathlib import Path


MEMORY_DIR = Path(__file__).resolve().parent / "memory"
MEMORY_DIR.mkdir(parents=True, exist_ok=True)


def get_current_time():
    """Return the current local date and time."""
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def save_note(content: str):
    """Save a note in the local memory file."""
    note_file = MEMORY_DIR / "notes.txt"

    with note_file.open("a", encoding="utf-8") as file:
        file.write(content + "\n")

    return "Note successfully saved."


def read_notes():
    """Read previously saved notes."""
    note_file = MEMORY_DIR / "notes.txt"

    if not note_file.exists():
        return "No notes available."

    return note_file.read_text(encoding="utf-8")


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current local date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Save information provided by the user.",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": "Information to save",
                    }
                },
                "required": ["content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_notes",
            "description": "Read information saved previously.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
]


AVAILABLE_FUNCTIONS = {
    "get_current_time": get_current_time,
    "save_note": save_note,
    "read_notes": read_notes,
}
