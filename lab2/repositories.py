from typing import Dict, List, Optional, Set
from models import Lecture, Student


class StudentRepository:
    def __init__(self) -> None:
        self._students: Dict[int, Student] = {}

    def addOrUpdate(self, student: Student) -> None:
        self._students[student.id] = student

    def removeById(self, id: int) -> None:
        self._students.pop(id, None)

    def listAll(self) -> List[Student]:
        return list(self._students.values())

    def getById(self, id: int) -> Optional[Student]:
        return self._students.get(id)


class LectureRepository:
    def __init__(self, student_repository: Optional[StudentRepository] = None) -> None:
        self._lectures: Dict[int, Lecture] = {}
        self._enrollments: Dict[int, Set[int]] = {}
        self._has_external_student_repo: bool = student_repository is not None
        self._student_repository: StudentRepository = (
            student_repository if student_repository is not None else StudentRepository()
        )

    def addOrUpdate(self, lecture: Lecture) -> None:
        self._lectures[lecture.id] = lecture
        if lecture.id not in self._enrollments:
            self._enrollments[lecture.id] = set()

    def removeById(self, id: int) -> None:
        self._lectures.pop(id, None)
        self._enrollments.pop(id, None)

    def listAll(self) -> List[Lecture]:
        return list(self._lectures.values())

    def getById(self, id: int) -> Optional[Lecture]:
        return self._lectures.get(id)

    def assignStudentToLecture(self, lecture_id: int, student_id: int) -> None:
        if lecture_id not in self._lectures:
            raise ValueError(f"Lecture with id {lecture_id} does not exist.")
        if self._has_external_student_repo and self._student_repository.getById(student_id) is None:
            raise ValueError(f"Student with id {student_id} does not exist.")

        self._enrollments.setdefault(lecture_id, set()).add(student_id)

    def removeStudentFromLecture(self, lecture_id: int, student_id: int) -> None:
        if lecture_id in self._enrollments:
            self._enrollments[lecture_id].discard(student_id)

    def listStudents(self, id: int) -> List[Student]:
        if id not in self._lectures:
            return []

        enrolled_ids = self._enrollments.get(id, set())
        students: List[Student] = []
        stale_ids: Set[int] = set()

        for s_id in enrolled_ids:
            student = self._student_repository.getById(s_id)
            if student is not None:
                students.append(student)
            else:
                stale_ids.add(s_id)

        if stale_ids:
            self._enrollments[id] -= stale_ids

        return students