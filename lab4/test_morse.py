import pytest
from morse import from_morse, UNKNOWN_CHAR


@pytest.mark.parametrize("morse_code, expected", [
    (".-", "A"),
    (".-.-", "Ą"),
    ("-...", "B"),
    ("-.-.", "C"),
    ("-.-..", "Ć"),
    ("-..", "D"),
    (".", "E"),
    ("..-..", "Ę"),
    ("..-.", "F"),
    ("--.", "G"),
    ("....", "H"),
    ("..", "I"),
    (".---", "J"),
    ("-.-", "K"),
    (".-..", "L"),
    (".-..-", "Ł"),
    ("--", "M"),
    ("-.", "N"),
    ("--.--", "Ń"),
    ("---", "O"),
    ("---.", "Ó"),
    (".--.", "P"),
    ("--.-", "Q"),
    (".-.", "R"),
    ("...", "S"),
    ("...-...", "Ś"),
    ("-", "T"),
    ("..-", "U"),
    ("...-", "V"),
    (".--", "W"),
    ("-..-", "X"),
    ("-.--", "Y"),
    ("--..", "Z"),
    ("--..-.", "Ź"),
    ("--..-", "Ż"),
])
def test_polish_alphabet(morse_code, expected):
    assert from_morse(morse_code) == expected


@pytest.mark.parametrize("morse_code, expected", [
    ("-----", "0"),
    (".----", "1"),
    ("..---", "2"),
    ("...--", "3"),
    ("....-", "4"),
    (".....", "5"),
    ("-....", "6"),
    ("--...", "7"),
    ("---..", "8"),
    ("----.", "9"),
])
def test_digits(morse_code, expected):
    assert from_morse(morse_code) == expected


@pytest.mark.parametrize("morse_code, expected", [
    (".-.-.-", "."),
    ("--..--", ","),
    ("..--..", "?"),
    (".----.", "'"),
    ("-.-.--", "!"),
    ("-..-.", "/"),
    ("-.--.", "("),
    ("-.--.-", ")"),
    (".-...", "&"),
    ("---...", ":"),
    ("-.-.-.", ";"),
    ("-...-", "="),
    (".-.-.", "+"),
    ("-....-", "-"),
    ("..--.-", "_"),
    (".-..-.", '"'),
    ("...-..-", "$"),
    (".--.-.", "@"),
])
def test_punctuation_and_symbols(morse_code, expected):
    assert from_morse(morse_code) == expected


def test_longer_text_with_slash_separator():
    morse = "-.-. --.. . ...-... -.-.. / ...-... .-- .. . -.-. .. . -.-.--"
    assert from_morse(morse) == "CZEŚĆ ŚWIECIE!"


def test_longer_text_with_triple_space_separator():
    morse = "... --- ...   ..--- ----- ..--- -...."
    assert from_morse(morse) == "SOS 2026"


def test_polish_pangram_fragment():
    morse = "--.. .- --..- ---. .-..- -.-.. / --. ..-.. ...-... .-.. .-.-"
    assert from_morse(morse) == "ZAŻÓŁĆ GĘŚLĄ"


def test_empty_and_whitespace_input():
    assert from_morse("") == ""
    assert from_morse("   ") == ""


def test_invalid_morse_sequence():
    assert from_morse("........") == UNKNOWN_CHAR


def test_unsupported_characters():
    assert from_morse("abc") == UNKNOWN_CHAR
    assert from_morse("@#$") == UNKNOWN_CHAR


def test_mixed_valid_and_invalid_sequences():
    morse = ".- ........ -.-. / .---- invalid"
    assert from_morse(morse) == f"A{UNKNOWN_CHAR}C 1{UNKNOWN_CHAR}"