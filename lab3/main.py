from repository import NotesRepository
from chat import Chat


def main():
    repo = NotesRepository("notes.db")
    api_key = ""
    chat = Chat(repository=repo, api_key=api_key)

    while True:
        command = input("Enter command (add, delete, list, ask, exit): ").strip().lower()

        if command == "add":
            title = input("Enter title: ").strip()
            content = input("Enter content: ").strip()
            note = repo.add_note(title, content)
            print(f"Note added with ID: {note.id}")

        elif command == "delete":
            try:
                note_id = int(input("Enter note ID to delete: ").strip())
                repo.delete_note(note_id)
                print(f"Note {note_id} deleted.")
            except ValueError:
                print("Invalid ID.")

        elif command == "list":
            notes = repo.get_all_notes()
            if not notes:
                print("No notes found.")
            else:
                for note in notes:
                    print(f"[{note.id}] {note.title}: {note.content}")

        elif command == "ask":
            question = input("Enter your question: ").strip()
            answer = chat.getAnswer(question)
            print(f"Answer: {answer}")

        elif command == "exit":
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()