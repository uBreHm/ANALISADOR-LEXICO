class LexicalError:
    def __init__(self, message, lexeme, line):
        self.message = message
        self.lexeme = lexeme
        self.line = line

    def get_message(self):
        return self.message

    def get_lexeme(self):
        return self.lexeme

    def get_line(self):
        return self.line

    def __str__(self):
        if not self.lexeme:
            return f"Erro lexico - Linha {self.line} - {self.message}"
        return f"Erro lexico - Linha {self.line} - {self.message}: {self.lexeme}"
