import pytest
from models import Lecture, Student
from repositories import LectureRepository, StudentRepository


@pytest.fixture
def repos():
    student_repo = StudentRepository()
    lecture_repo = LectureRepository(student_repo)
    return student_repo, lecture_repo


def test_assign_and_list_students_on_multiple_lectures(repos):
    student_repo, lecture_repo = repos

    s1 = Student(1, "Kowalski")
    s2 = Student(2, "Nowak")
    s3 = Student(3, "Wiśniewski")
    l1 = Lecture(101, "Matematyka")
    l2 = Lecture(102, "Fizyka")

    student_repo.addOrUpdate(s1)
    student_repo.addOrUpdate(s2)
    student_repo.addOrUpdate(s3)
    lecture_repo.addOrUpdate(l1)
    lecture_repo.addOrUpdate(l2)

    lecture_repo.assignStudentToLecture(101, 1)
    lecture_repo.assignStudentToLecture(101, 2)
    lecture_repo.assignStudentToLecture(102, 2)
    lecture_repo.assignStudentToLecture(102, 3)

    mat_students = lecture_repo.listStudents(101)
    assert len(mat_students) == 2
    assert s1 in mat_students
    assert s2 in mat_students
    assert s3 not in mat_students

    fiz_students = lecture_repo.listStudents(102)
    assert len(fiz_students) == 2
    assert s2 in fiz_students
    assert s3 in fiz_students


def test_removing_student_removes_assignment_from_all_lectures(repos):
    student_repo, lecture_repo = repos

    s1 = Student(1, "Kowalski")
    s2 = Student(2, "Nowak")
    l1 = Lecture(101, "Matematyka")
    l2 = Lecture(102, "Fizyka")

    student_repo.addOrUpdate(s1)
    student_repo.addOrUpdate(s2)
    lecture_repo.addOrUpdate(l1)
    lecture_repo.addOrUpdate(l2)

    lecture_repo.assignStudentToLecture(101, 1)
    lecture_repo.assignStudentToLecture(101, 2)
    lecture_repo.assignStudentToLecture(102, 1)

    student_repo.removeById(1)

    assert lecture_repo.listStudents(101) == [s2]
    assert lecture_repo.listStudents(102) == []


def test_updating_student_and_lecture_reflects_in_related_places(repos):
    student_repo, lecture_repo = repos

    student_repo.addOrUpdate(Student(1, "Kowalski"))
    lecture_repo.addOrUpdate(Lecture(101, "Matematyka"))
    lecture_repo.assignStudentToLecture(101, 1)

    student_repo.addOrUpdate(Student(1, "Kowalski-Nowak"))
    lecture_repo.addOrUpdate(Lecture(101, "Matematyka Dyskretna"))

    updated_lecture = lecture_repo.getById(101)
    assert updated_lecture is not None
    assert updated_lecture.name == "Matematyka Dyskretna"

    students_on_lecture = lecture_repo.listStudents(101)
    assert len(students_on_lecture) == 1
    assert students_on_lecture[0] == Student(1, "Kowalski-Nowak")


def test_list_students_for_empty_or_non_existent_lecture(repos):
    _, lecture_repo = repos
    lecture_repo.addOrUpdate(Lecture(101, "Matematyka"))

    assert lecture_repo.listStudents(101) == []
    assert lecture_repo.listStudents(999) == []


def test_assign_non_existent_student_raises_error(repos):
    _, lecture_repo = repos
    lecture_repo.addOrUpdate(Lecture(101, "Matematyka"))

    with pytest.raises(ValueError):
        lecture_repo.assignStudentToLecture(101, 999)