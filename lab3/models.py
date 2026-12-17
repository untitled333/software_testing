from dataclasses import dataclass

@dataclass
class Note:
    id: int | None
    title: str
    content: str