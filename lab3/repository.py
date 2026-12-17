import sqlite3
from models import Note

class NotesRepository:
    def __init__(self, db_path: str = "notes.db"):
        self.connection = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self) -> None:
        query = """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        );
        """
        with self.connection:
            self.connection.execute(query)

    def add_note(self, title: str, content: str) -> Note:
        query = "INSERT INTO notes (title, content) VALUES (?, ?);"
        with self.connection:
            cursor = self.connection.execute(query, (title, content))
            new_id = cursor.lastrowid
        return Note(id=new_id, title=title, content=content)

    def delete_note(self, note_id: int) -> None:
        query = "DELETE FROM notes WHERE id = ?;"
        with self.connection:
            self.connection.execute(query, (note_id,))

    def get_all_notes(self) -> list[Note]:
        query = "SELECT id, title, content FROM notes;"
        cursor = self.connection.execute(query)
        rows = cursor.fetchall()
        return [Note(id=row[0], title=row[1], content=row[2]) for row in rows]

    def get_note_by_id(self, note_id: int) -> Note | None:
        query = "SELECT id, title, content FROM notes WHERE id = ?;"
        cursor = self.connection.execute(query, (note_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        return Note(id=row[0], title=row[1], content=row[2])