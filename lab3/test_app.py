from unittest.mock import MagicMock
from models import Note
from repository import NotesRepository
from chat import Chat

def test_add_note():
    repo = NotesRepository(":memory:")
    initial_count = len(repo.get_all_notes())

    note = repo.add_note("Shopping", "Buy milk and bread")
    notes = repo.get_all_notes()

    assert len(notes) == initial_count + 1
    assert note.id == 1
    assert notes[0].title == "Shopping"
    assert notes[0].content == "Buy milk and bread"

def test_delete_note():
    repo = NotesRepository(":memory:")
    note = repo.add_note("Temp", "Temporary note")
    assert len(repo.get_all_notes()) == 1

    repo.delete_note(note.id)

    assert len(repo.get_all_notes()) == 0
    assert repo.get_note_by_id(note.id) is None

def test_get_all_notes():
    repo = NotesRepository(":memory:")
    repo.add_note("Note 1", "Content 1")
    repo.add_note("Note 2", "Content 2")

    notes = repo.get_all_notes()

    assert len(notes) == 2
    assert notes[0] == Note(id=1, title="Note 1", content="Content 1")
    assert notes[1] == Note(id=2, title="Note 2", content="Content 2")

def test_get_note_by_id():
    repo = NotesRepository(":memory:")
    created = repo.add_note("Meeting", "Team sync at 10:00")

    fetched = repo.get_note_by_id(created.id)

    assert fetched == Note(id=created.id, title="Meeting", content="Team sync at 10:00")
    assert repo.get_note_by_id(999) is None

def test_chat_fetches_notes_and_builds_prompt():
    mock_repo = MagicMock()
    mock_repo.get_all_notes.return_value = [
        Note(id=1, title="WiFi", content="Password is secret123")
    ]

    mock_llm = MagicMock()
    mock_llm.models.generate_content.return_value.text = "Your WiFi password is secret123."

    chat = Chat(repository=mock_repo, llm_client=mock_llm)
    answer = chat.getAnswer("What is my WiFi password?")

    assert answer == "Your WiFi password is secret123."
    mock_repo.get_all_notes.assert_called_once()

    sent_prompt = mock_llm.models.generate_content.call_args.kwargs["contents"]
    assert "Password is secret123" in sent_prompt
    assert "What is my WiFi password?" in sent_prompt

def test_e2e_workflow():
    repo = NotesRepository(":memory:")
    repo.add_note("Flight", "Flight to Warsaw departs at 14:30")
    repo.add_note("Hotel", "Booking code is 5588")

    mock_llm = MagicMock()
    mock_llm.models.generate_content.return_value.text = "Your flight departs at 14:30."

    chat = Chat(repository=repo, llm_client=mock_llm)
    answer = chat.getAnswer("When does my flight depart?")

    assert answer == "Your flight departs at 14:30."
    sent_prompt = mock_llm.models.generate_content.call_args.kwargs["contents"]
    assert "Flight to Warsaw departs at 14:30" in sent_prompt
    assert "Booking code is 5588" in sent_prompt