from src.arithmos.lexer import Lexer


def test_current_char():
    lexer = Lexer("12 + 3")

    assert lexer._current_char() == "1"


def test_peek():
    lexer = Lexer("12 + 3")

    assert lexer._peek() == "2"
    assert lexer.pos == 0


def test_advance():
    lexer = Lexer("12 + 3")

    lexer._advance()

    assert lexer.pos == 1
    assert lexer._current_char() == "2"


def test_current_char_at_eof():
    lexer = Lexer("")

    assert lexer._current_char() is None


def test_peek_at_eof():
    lexer = Lexer("")

    assert lexer._peek() is None
