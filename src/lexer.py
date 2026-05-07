from token_type import TokenType
from token import Token
from lexical_error import LexicalError
from lexer_result import LexerResult


class Lexer:
    def __init__(self, source):
        self.source = source if source else ""
        self.tokens = []
        self.errors = []
        self.current = 0
        self.line = 1

    def analyze(self):
        """Realiza a análise léxica do código-fonte"""
        while not self._is_at_end():
            c = self._peek()

            if self._is_whitespace(c):
                self._consume_whitespace()
            elif self._is_letter(c):
                self._read_identifier_or_reserved_word()
            elif self._is_digit(c):
                self._read_number()
            elif c == '_':
                self._read_invalid_identifier("identificador nao pode iniciar com subtraco")
            else:
                self._read_symbol()

        return LexerResult(self.tokens, self.errors)

    def _consume_whitespace(self):
        c = self._advance()
        if c == '\n':
            self.line += 1

    def _read_identifier_or_reserved_word(self):
        start = self.current
        token_line = self.line

        while not self._is_at_end() and self._is_identifier_part(self._peek()):
            self._advance()

        lexeme = self.source[start:self.current]

        if len(lexeme) > 25:
            self.errors.append(LexicalError("identificador excede 25 caracteres", lexeme, token_line))
            return

        token_type = TokenType.reserved_word(lexeme)
        self.tokens.append(Token(token_type, lexeme, token_line))

    def _read_invalid_identifier(self, message):
        start = self.current
        token_line = self.line

        while not self._is_at_end() and self._is_identifier_part(self._peek()):
            self._advance()

        self.errors.append(LexicalError(message, self.source[start:self.current], token_line))

    def _read_number(self):
        start = self.current
        token_line = self.line

        while not self._is_at_end() and self._is_digit(self._peek()):
            self._advance()

        is_real = False
        integer_digits = self.current - start
        decimal_digits = 0

        if not self._is_at_end() and self._peek() == '.':
            is_real = True
            self._advance()

            decimal_start = self.current
            while not self._is_at_end() and self._is_digit(self._peek()):
                self._advance()
            decimal_digits = self.current - decimal_start

            if decimal_digits == 0:
                self.errors.append(LexicalError("numero real malformado", self.source[start:self.current], token_line))
                return

        lexeme = self.source[start:self.current]

        if is_real:
            if integer_digits > 10:
                self.errors.append(LexicalError("numero real possui mais de 10 digitos antes do ponto", lexeme, token_line))
                return

            if decimal_digits > 10:
                self.errors.append(LexicalError("numero real possui mais de 10 digitos depois do ponto", lexeme, token_line))
                return
        else:
            if integer_digits > 6:
                self.errors.append(LexicalError("numero inteiro possui mais de 6 digitos", lexeme, token_line))
                return

        self.tokens.append(Token(TokenType.NUMBER, lexeme, token_line))

    def _read_symbol(self):
        token_line = self.line
        c = self._advance()

        if c == '=':
            self._add_token(TokenType.EQUAL if self._match('=') else TokenType.ASSIGN, token_line)
        elif c == '<':
            self._add_token(TokenType.LESS_EQUAL if self._match('=') else TokenType.LESS, token_line)
        elif c == '>':
            self._add_token(TokenType.GREATER_EQUAL if self._match('=') else TokenType.GREATER, token_line)
        elif c == '!':
            if self._match('='):
                self._add_token(TokenType.NOT_EQUAL, token_line)
            else:
                self.errors.append(LexicalError("operador ! invalido, esperado !=", "!", token_line))
        elif c == '/':
            self._read_slash(token_line)
        elif c == '+':
            self.tokens.append(Token(TokenType.PLUS, "+", token_line))
        elif c == '-':
            self.tokens.append(Token(TokenType.MINUS, "-", token_line))
        elif c == '*':
            self.tokens.append(Token(TokenType.MULTIPLY, "*", token_line))
        elif c == '{':
            self.tokens.append(Token(TokenType.OPEN_BRACE, "{", token_line))
        elif c == '}':
            self.tokens.append(Token(TokenType.CLOSE_BRACE, "}", token_line))
        elif c == '(':
            self.tokens.append(Token(TokenType.OPEN_PAREN, "(", token_line))
        elif c == ')':
            self.tokens.append(Token(TokenType.CLOSE_PAREN, ")", token_line))
        elif c == ',':
            self.tokens.append(Token(TokenType.COMMA, ",", token_line))
        elif c == ';':
            self.tokens.append(Token(TokenType.SEMICOLON, ";", token_line))
        else:
            self.errors.append(LexicalError("simbolo invalido", c, token_line))

    def _read_slash(self, token_line):
        if self._match('/'):
            # Comentário de linha
            while not self._is_at_end() and self._peek() != '\n':
                self._advance()
            return

        if self._match('*'):
            # Comentário de bloco
            self._read_block_comment(token_line)
            return

        # Operador de divisão
        self.tokens.append(Token(TokenType.DIVIDE, "/", token_line))

    def _read_block_comment(self, token_line):
        while not self._is_at_end():
            c = self._advance()
            if c == '\n':
                self.line += 1

            if c == '*' and self._match('/'):
                return

        self.errors.append(LexicalError("comentario de bloco nao fechado", "/*", token_line))

    def _add_token(self, token_type, token_line):
        self.tokens.append(Token(token_type, token_type.get_symbol(), token_line))

    def _match(self, expected):
        if self._is_at_end() or self.source[self.current] != expected:
            return False
        self.current += 1
        return True

    def _advance(self):
        char = self.source[self.current]
        self.current += 1
        return char

    def _peek(self):
        if self._is_at_end():
            return '\0'
        return self.source[self.current]

    def _is_at_end(self):
        return self.current >= len(self.source)

    def _is_whitespace(self, c):
        return c in (' ', '\r', '\t', '\n')

    def _is_letter(self, c):
        return ('a' <= c <= 'z') or ('A' <= c <= 'Z')

    def _is_digit(self, c):
        return '0' <= c <= '9'

    def _is_identifier_part(self, c):
        return self._is_letter(c) or self._is_digit(c) or c == '_'
