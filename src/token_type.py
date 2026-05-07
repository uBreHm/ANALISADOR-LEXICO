from enum import Enum


class TokenType(Enum):
    INT = (1, "int")
    FLOAT = (2, "float")
    RETURN = (3, "return")
    PRINT = (4, "print")
    IF = (5, "if")
    ELSE = (6, "else")
    WHILE = (7, "while")
    ID = (8, "ID")
    NUMBER = (9, "NUMBER")
    PLUS = (10, "+")
    MINUS = (11, "-")
    MULTIPLY = (12, "*")
    DIVIDE = (13, "/")
    ASSIGN = (14, "=")
    EQUAL = (15, "==")
    NOT_EQUAL = (16, "!=")
    LESS = (17, "<")
    GREATER = (18, ">")
    LESS_EQUAL = (19, "<=")
    GREATER_EQUAL = (20, ">=")
    OPEN_BRACE = (21, "{")
    CLOSE_BRACE = (22, "}")
    OPEN_PAREN = (23, "(")
    CLOSE_PAREN = (24, ")")
    COMMA = (25, ",")
    SEMICOLON = (26, ";")

    def __init__(self, code, symbol):
        self.code = code
        self.symbol = symbol

    def get_code(self):
        return self.code

    def get_symbol(self):
        return self.symbol

    @staticmethod
    def reserved_word(lexeme):
        """Retorna o TokenType para uma palavra-chave ou ID para identificadores"""
        reserved_words = {
            "int": TokenType.INT,
            "float": TokenType.FLOAT,
            "return": TokenType.RETURN,
            "print": TokenType.PRINT,
            "if": TokenType.IF,
            "else": TokenType.ELSE,
            "while": TokenType.WHILE,
        }
        return reserved_words.get(lexeme, TokenType.ID)
