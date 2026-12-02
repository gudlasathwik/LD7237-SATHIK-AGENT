from tools import add_note, list_notes


class LocalAgent:
    """A simple, local command-based agent demo."""

    def respond(self, message):
        command, _, details = message.partition(" ")
        command = command.lower()
        details = details.strip()

        if command == "help":
            return (
                "Commands: remember <text> (save a note), "
                "notes (show saved notes), help, quit."
            )
        if command == "remember":
            if not details:
                return "Please provide text to remember."
            add_note(details)
            return "I saved that in memory/notes.txt."
        if command == "notes":
            notes = list_notes()
            return "\n".join(f"- {note}" for note in notes) if notes else "No notes yet."
        return "I can help with 'remember <text>' or 'notes'. Type 'help' for options."
