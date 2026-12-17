from google import genai
from repository import NotesRepository

class Chat:
    def __init__(self, repository: NotesRepository, llm_client=None, api_key: str | None = None):
        self.repository = repository
        if llm_client is not None:
            self.client = llm_client
        else:
            self.client = genai.Client(api_key=api_key)

    def getAnswer(self, question: str) -> str:
        notes = self.repository.get_all_notes()

        if not notes:
            notes_context = "No notes available."
        else:
            notes_context = "\n".join(
                f"- {note.title}: {note.content}" for note in notes
            )

        prompt = (
            f"You are an assistant that answers user questions based on their notes.\n"
            f"Here are the saved notes:\n"
            f"{notes_context}\n\n"
            f"User question: {question}"
        )

        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )

        return response.text