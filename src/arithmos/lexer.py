from typing import Optional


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
