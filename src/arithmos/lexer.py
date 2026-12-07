from typing import Optional
from tokens import Token, TokenType


class Lexer:
    def __init__(self, text: str) -> None:
        self.text = text
        self.pos = 0

    def _current_char(self) -> Optional[str]:
        """Retrieve the character at the current position, or None if at EOF."""
        if self.pos >= len(self.text):
            return None
        return self.text[self.pos]

    def _peek(self) -> Optional[str]:
        """Look at the next character without advancing the position."""
        peek_pos = self.pos + 1
        if peek_pos >= len(self.text):
            return None
        return self.text[peek_pos]

    def _advance(self) -> None:
        """Move the position forward by exactly one character."""
        self.pos += 1

    def _skip_whitespace(self) -> None:
        """Skip over spaces so the lexer can ignore them."""
        while self._current_char() is not None and self._current_char().isspace():
            self._advance()

    def _number(self) -> Token:
        """Read an integer or floating-point number."""
        pos = self.pos
        num_str = ""
        is_float = False

        while self._current_char() is not None and (
            self._current_char().isdigit() or self._current_char() == "."
        ):
            if self._current_char() == ".":
                is_float = True
            num_str += self._current_char()
            self._advance()

        value = float(num_str) if is_float else int(num_str)
        return Token(TokenType.NUMBER, value, pos)

    def get_next_token(self) -> Token:
        """Find and return the next token in the input text."""
        while self._current_char() is not None:
            if self._current_char().isspace():
                self._skip_whitespace()
                continue

            if self._current_char().isdigit():
                return self._number()

            pos = self.pos
            char = self._current_char()

            if char == "+":
                self._advance()
                return Token(TokenType.PLUS, "+", pos)
            if char == "-":
                self._advance()
                return Token(TokenType.MINUS, "-", pos)
            if char == "*":
                self._advance()
                if self._current_char() == "*":
                    self._advance()
                    return Token(TokenType.POW, "**", pos)
                return Token(TokenType.MULT, "*", pos)
            if char == "/":
                self._advance()
                if self._current_char() == "/":
                    self._advance()
                    return Token(TokenType.FLOOR_DIV, "//", pos)
                return Token(TokenType.DIV, "/", pos)
            if char == "%":
                self._advance()
                return Token(TokenType.MOD, "%", pos)
            if char == "^":
                self._advance()
                return Token(TokenType.POW, "^", pos)
            if char == "(":
                self._advance()
                return Token(TokenType.LPAREN, "(", pos)
            if char == ")":
                self._advance()
                return Token(TokenType.RPAREN, ")", pos)

            raise Exception(f"Unexpected character: {char}")

        return Token(TokenType.EOF, None, self.pos)
