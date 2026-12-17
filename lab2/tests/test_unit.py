import pytest
from models import Lecture, Student
from repositories import LectureRepository, StudentRepository


def test_student_eq_and_hash():
    s1 = Student(1, "Kowalski")
    s2 = Student(1, "Kowalski")
    s3 = Student(2, "Nowak")

    assert s1 == s2
    assert s1 != s3
    assert s1 != "not a student"
    assert hash(s1) == hash(s2)

    students_set = {s1, s2, s3}
    assert len(students_set) == 2

    students_dict = {s1: "Grupa A"}
    assert students_dict[s2] == "Grupa A"


def test_lecture_eq_and_hash():
    l1 = Lecture(101, "Matematyka")
    l2 = Lecture(101, "Matematyka")
    l3 = Lecture(102, "Fizyka")

    assert l1 == l2
    assert l1 != l3
    assert l1 != 101
    assert hash(l1) == hash(l2)

    lectures_set = {l1, l2, l3}
    assert len(lectures_set) == 2

    lectures_dict = {l1: "Sala 10"}
    assert lectures_dict[l2] == "Sala 10"


@pytest.fixture
def student_repo() -> StudentRepository:
    return StudentRepository()


def test_student_repo_add_and_get_by_id(student_repo: StudentRepository):
    student = Student(1, "Kowalski")
    student_repo.addOrUpdate(student)

    fetched = student_repo.getById(1)
    assert fetched == student
    assert student_repo.getById(999) is None


def test_student_repo_update_existing(student_repo: StudentRepository):
    student_repo.addOrUpdate(Student(1, "Kowalski"))
    student_repo.addOrUpdate(Student(1, "Nowak"))

    all_students = student_repo.listAll()
    assert len(all_students) == 1
    assert student_repo.getById(1) == Student(1, "Nowak")


def test_student_repo_add_duplicate_overwrites(student_repo: StudentRepository):
    s1 = Student(1, "Kowalski")
    s2 = Student(1, "Kowalski")

    student_repo.addOrUpdate(s1)
    student_repo.addOrUpdate(s2)

    assert len(student_repo.listAll()) == 1
    assert student_repo.getById(1) == s2


def test_student_repo_list_all(student_repo: StudentRepository):
    assert student_repo.listAll() == []

    s1 = Student(1, "Kowalski")
    s2 = Student(2, "Nowak")
    student_repo.addOrUpdate(s1)
    student_repo.addOrUpdate(s2)

    result = student_repo.listAll()
    assert len(result) == 2
    assert s1 in result
    assert s2 in result


def test_student_repo_remove_by_id(student_repo: StudentRepository):
    student_repo.addOrUpdate(Student(1, "Kowalski"))
    student_repo.removeById(1)

    assert student_repo.getById(1) is None
    assert student_repo.listAll() == []


def test_student_repo_remove_non_existent_does_not_raise(student_repo: StudentRepository):
    student_repo.removeById(999)
    assert student_repo.listAll() == []


@pytest.fixture
def lecture_repo() -> LectureRepository:
    return LectureRepository()


def test_lecture_repo_add_and_get_by_id(lecture_repo: LectureRepository):
    lecture = Lecture(101, "Algorytmy")
    lecture_repo.addOrUpdate(lecture)

    assert lecture_repo.getById(101) == lecture
    assert lecture_repo.getById(999) is None


def test_lecture_repo_update_existing(lecture_repo: LectureRepository):
    lecture_repo.addOrUpdate(Lecture(101, "Algorytmy"))
    lecture_repo.addOrUpdate(Lecture(101, "Struktury danych"))

    assert len(lecture_repo.listAll()) == 1
    assert lecture_repo.getById(101) == Lecture(101, "Struktury danych")


def test_lecture_repo_add_duplicate_overwrites(lecture_repo: LectureRepository):
    l1 = Lecture(101, "Algorytmy")
    l2 = Lecture(101, "Algorytmy")

    lecture_repo.addOrUpdate(l1)
    lecture_repo.addOrUpdate(l2)

    assert len(lecture_repo.listAll()) == 1
    assert lecture_repo.getById(101) == l2


def test_lecture_repo_list_all(lecture_repo: LectureRepository):
    assert lecture_repo.listAll() == []

    l1 = Lecture(101, "Algorytmy")
    l2 = Lecture(102, "Bazy danych")
    lecture_repo.addOrUpdate(l1)
    lecture_repo.addOrUpdate(l2)

    result = lecture_repo.listAll()
    assert len(result) == 2
    assert l1 in result
    assert l2 in result


def test_lecture_repo_remove_by_id(lecture_repo: LectureRepository):
    lecture_repo.addOrUpdate(Lecture(101, "Algorytmy"))
    lecture_repo.removeById(101)

    assert lecture_repo.getById(101) is None
    assert lecture_repo.listAll() == []


def test_lecture_repo_remove_non_existent_does_not_raise(lecture_repo: LectureRepository):
    lecture_repo.removeById(999)
    assert lecture_repo.listAll() == []


def test_lecture_repo_assign_and_remove_student_isolated(lecture_repo: LectureRepository):
    lecture_repo.addOrUpdate(Lecture(101, "Algorytmy"))

    lecture_repo.assignStudentToLecture(101, 1)
    lecture_repo.assignStudentToLecture(101, 2)
    lecture_repo.assignStudentToLecture(101, 1)

    assert lecture_repo._enrollments[101] == {1, 2}

    lecture_repo.removeStudentFromLecture(101, 1)
    assert lecture_repo._enrollments[101] == {2}

    lecture_repo.removeStudentFromLecture(101, 999)
    lecture_repo.removeStudentFromLecture(999, 2)


def test_lecture_repo_assign_to_non_existent_lecture_raises(lecture_repo: LectureRepository):
    with pytest.raises(ValueError):
        lecture_repo.assignStudentToLecture(999, 1)