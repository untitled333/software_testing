from main import run_command
from repositories import LectureRepository, StudentRepository

def test_e2e_complete_user_journey(capsys):
    # Scenariusz 1: Pełny cykl zarządzania studentami i przedmiotami (help, tworzenie, przypisywanie, usuwanie i exit).
    student_repo = StudentRepository()
    lecture_repo = LectureRepository(student_repo)

    assert run_command(student_repo, lecture_repo, "help") is True
    assert "Dostępne komendy" in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "student create 1 Kowalski") is True
    assert run_command(student_repo, lecture_repo, "student create 2 Nowak") is True
    assert run_command(student_repo, lecture_repo, "lecture create 101 Programowanie") is True
    assert run_command(student_repo, lecture_repo, "lecture create 102 Bazy Danych") is True
    capsys.readouterr()

    assert run_command(student_repo, lecture_repo, "student ls") is True
    out = capsys.readouterr().out
    assert "1: Kowalski" in out
    assert "2: Nowak" in out

    assert run_command(student_repo, lecture_repo, "lecture ls") is True
    out = capsys.readouterr().out
    assert "101: Programowanie" in out
    assert "102: Bazy Danych" in out

    assert run_command(student_repo, lecture_repo, "student get 1") is True
    assert "ID: 1, Nazwisko: Kowalski" in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "lecture get 102") is True
    assert "ID: 102, Nazwa: Bazy Danych" in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "lecture students add 101 1") is True
    assert run_command(student_repo, lecture_repo, "lecture students add 101 2") is True
    capsys.readouterr()

    assert run_command(student_repo, lecture_repo, "lecture students ls 101") is True
    out = capsys.readouterr().out
    assert "1: Kowalski" in out
    assert "2: Nowak" in out

    assert run_command(student_repo, lecture_repo, "lecture students rm 101 1") is True
    assert run_command(student_repo, lecture_repo, "student rm 2") is True
    capsys.readouterr()

    assert run_command(student_repo, lecture_repo, "lecture students ls 101") is True
    assert "Brak studentów przypisanych do tego przedmiotu." in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "lecture rm 102") is True
    assert run_command(student_repo, lecture_repo, "lecture get 102") is True
    assert "Nie znaleziono przedmiotu o id 102." in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "exit") is False


def test_e2e_updates_and_error_handling(capsys):
    # Scenariusz 2: Aktualizacja istniejących danych oraz obsługa błędnych komend przez interfejs tekstowy.
    student_repo = StudentRepository()
    lecture_repo = LectureRepository(student_repo)

    assert run_command(student_repo, lecture_repo, "unknown command") is True
    assert "Nieznana komenda" in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "student get abc") is True
    assert "Błąd:" in capsys.readouterr().out

    run_command(student_repo, lecture_repo, "lecture create 201 Algorytmy")
    capsys.readouterr()

    assert run_command(student_repo, lecture_repo, "lecture students add 201 999") is True
    assert "Błąd:" in capsys.readouterr().out

    run_command(student_repo, lecture_repo, "student create 10 Zieliński")
    run_command(student_repo, lecture_repo, "student create 10 Wiśniewski")
    run_command(student_repo, lecture_repo, "lecture create 201 Algorytmy i Struktury")
    run_command(student_repo, lecture_repo, "lecture students add 201 10")
    capsys.readouterr()

    assert run_command(student_repo, lecture_repo, "lecture get 201") is True
    assert "ID: 201, Nazwa: Algorytmy i Struktury" in capsys.readouterr().out

    assert run_command(student_repo, lecture_repo, "lecture students ls 201") is True
    assert "10: Wiśniewski" in capsys.readouterr().out