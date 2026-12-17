class Student:
    def __init__(self, id: int, surname: str) -> None:
        self.id: int = id
        self.surname: str = surname

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return False
        return self.id == other.id and self.surname == other.surname

    def __hash__(self) -> int:
        return hash((self.id, self.surname))

    def __repr__(self) -> str:
        return f"Student(id={self.id}, surname='{self.surname}')"


class Lecture:
    def __init__(self, id: int, name: str) -> None:
        self.id: int = id
        self.name: str = name

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Lecture):
            return False
        return self.id == other.id and self.name == other.name

    def __hash__(self) -> int:
        return hash((self.id, self.name))

    def __repr__(self) -> str:
        return f"Lecture(id={self.id}, name='{self.name}')"