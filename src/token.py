from token_type import TokenType


class Token:
    def __init__(self, token_type, lexeme, line):
        self.type = token_type
        self.lexeme = lexeme
        self.line = line

    def get_type(self):
        return self.type

    def get_lexeme(self):
        return self.lexeme

    def get_line(self):
        return self.line

    def __str__(self):
        return f"Token: {self.type.get_code()} - Lexema: {self.lexeme} - Linha: {self.line}"
