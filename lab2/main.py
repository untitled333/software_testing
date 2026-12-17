from models import Lecture, Student
from repositories import LectureRepository, StudentRepository

HELP_TEXT = """Dostępne komendy:
  help                                           - wyświetla listę wszystkich dostępnych komend
  exit                                           - kończy działanie programu
  student ls                                     - wyświetla listę wszystkich studentów
  student create <id> <surname>                  - dodaje lub aktualizuje studenta
  student get <id>                               - wyświetla dane studenta o podanym id
  student rm <id>                                - usuwa studenta z bazy
  lecture ls                                     - wyświetla listę wszystkich przedmiotów
  lecture create <id> <name>                     - dodaje lub aktualizuje przedmiot
  lecture get <id>                               - wyświetla dane przedmiotu o podanym id
  lecture rm <id>                                - usuwa przedmiot z bazy
  lecture students ls <lecture_id>               - wyświetla studentów przypisanych do przedmiotu
  lecture students add <lecture_id> <student_id> - przypisuje studenta do przedmiotu
  lecture students rm <lecture_id> <student_id>  - usuwa studenta z przedmiotu"""


def run_command(
    student_repository: StudentRepository,
    lecture_repository: LectureRepository,
    cmd: str,
) -> bool:
    parts = cmd.strip().split()
    if not parts:
        return True

    command = parts[0].lower()

    try:
        if command == "exit" and len(parts) == 1:
            return False

        if command == "help" and len(parts) == 1:
            print(HELP_TEXT)
            return True

        if command == "student" and len(parts) >= 2:
            action = parts[1].lower()

            if action == "ls" and len(parts) == 2:
                students = student_repository.listAll()
                if not students:
                    print("Brak studentów w bazie.")
                else:
                    for s in students:
                        print(f"{s.id}: {s.surname}")
                return True

            if action == "create" and len(parts) >= 4:
                student_id = int(parts[2])
                surname = " ".join(parts[3:])
                student_repository.addOrUpdate(Student(student_id, surname))
                print(f"Dodano/zaktualizowano studenta: {student_id} {surname}")
                return True

            if action == "get" and len(parts) == 3:
                student_id = int(parts[2])
                student = student_repository.getById(student_id)
                if student is None:
                    print(f"Nie znaleziono studenta o id {student_id}.")
                else:
                    print(f"ID: {student.id}, Nazwisko: {student.surname}")
                return True

            if action == "rm" and len(parts) == 3:
                student_id = int(parts[2])
                student_repository.removeById(student_id)
                print(f"Usunięto studenta o id {student_id} (jeśli istniał).")
                return True

        if command == "lecture" and len(parts) >= 2:
            action = parts[1].lower()

            if action == "ls" and len(parts) == 2:
                lectures = lecture_repository.listAll()
                if not lectures:
                    print("Brak przedmiotów w bazie.")
                else:
                    for lec in lectures:
                        print(f"{lec.id}: {lec.name}")
                return True

            if action == "create" and len(parts) >= 4:
                lecture_id = int(parts[2])
                name = " ".join(parts[3:])
                lecture_repository.addOrUpdate(Lecture(lecture_id, name))
                print(f"Dodano/zaktualizowano przedmiot: {lecture_id} {name}")
                return True

            if action == "get" and len(parts) == 3:
                lecture_id = int(parts[2])
                lecture = lecture_repository.getById(lecture_id)
                if lecture is None:
                    print(f"Nie znaleziono przedmiotu o id {lecture_id}.")
                else:
                    print(f"ID: {lecture.id}, Nazwa: {lecture.name}")
                return True

            if action == "rm" and len(parts) == 3:
                lecture_id = int(parts[2])
                lecture_repository.removeById(lecture_id)
                print(f"Usunięto przedmiot o id {lecture_id} (jeśli istniał).")
                return True

            if action == "students" and len(parts) >= 3:
                sub_action = parts[2].lower()

                if sub_action == "ls" and len(parts) == 4:
                    lecture_id = int(parts[3])
                    if lecture_repository.getById(lecture_id) is None:
                        print(f"Nie znaleziono przedmiotu o id {lecture_id}.")
                        return True

                    students = lecture_repository.listStudents(lecture_id)
                    if not students:
                        print("Brak studentów przypisanych do tego przedmiotu.")
                    else:
                        for s in students:
                            print(f"{s.id}: {s.surname}")
                    return True

                if sub_action == "add" and len(parts) == 5:
                    lecture_id = int(parts[3])
                    student_id = int(parts[4])
                    lecture_repository.assignStudentToLecture(lecture_id, student_id)
                    print(f"Przypisano studenta {student_id} do przedmiotu {lecture_id}.")
                    return True

                if sub_action == "rm" and len(parts) == 5:
                    lecture_id = int(parts[3])
                    student_id = int(parts[4])
                    lecture_repository.removeStudentFromLecture(lecture_id, student_id)
                    print(f"Usunięto studenta {student_id} z przedmiotu {lecture_id}.")
                    return True

        print("Nieznana komenda lub błędna składnia. Wpisz 'help', aby zobaczyć listę komend.")

    except ValueError as e:
        print(f"Błąd: {e}")

    return True


def main() -> None:
    student_repo = StudentRepository()
    lecture_repo = LectureRepository(student_repo)

    print("Baza danych studentów i przedmiotów. Wpisz 'help', aby uzyskać pomoc.")
    while True:
        try:
            cmd = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nZakończono działanie programu.")
            break

        if not run_command(student_repo, lecture_repo, cmd):
            print("Zakończono działanie programu.")
            break


if __name__ == "__main__":
    main()