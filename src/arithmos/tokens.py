from dataclasses import dataclass
from enum import Enum, auto
from typing import Any


class TokenType(Enum):
    # Numeric literals
    NUMBER = auto()

    # Math operators
    PLUS = auto()  # +
    MINUS = auto()  # -
    MULT = auto()  # *
    DIV = auto()  # /
    FLOOR_DIV = auto()  # //
    MOD = auto()  # %
    POW = auto()  # ^ or **

    LPAREN = auto()  # (
    RPAREN = auto()  # )

    EOF = auto()  # End of File/End of Input


@dataclass(frozen=True)
class Token:
    type: TokenType
    value: Any
    position: int

    def __repr__(self) -> str:
        """Custom clean string representation for easier debugging and printing."""
        # Handles strings cleanly while keeping numbers looking like numbers
        val_repr = f"'{self.value}'" if isinstance(self.value, str) else self.value
        return f"Token({self.type}, {val_repr}, {self.position})"
