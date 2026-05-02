import java.util.ArrayList;
import java.util.List;

public class Lexer {
    private final String source;
    private final List<Token> tokens = new ArrayList<>();
    private final List<LexicalError> errors = new ArrayList<>();
    private int current = 0;
    private int line = 1;

    public Lexer(String source) {
        this.source = source == null ? "" : source;
    }

    public LexerResult analyze() {
        while (!isAtEnd()) {
            char c = peek();

            if (isWhitespace(c)) {
                consumeWhitespace();
            } else if (isLetter(c)) {
                readIdentifierOrReservedWord();
            } else if (isDigit(c)) {
                readNumber();
            } else if (c == '_') {
                readInvalidIdentifier("identificador nao pode iniciar com subtraco");
            } else {
                readSymbol();
            }
        }

        return new LexerResult(tokens, errors);
    }

    private void consumeWhitespace() {
        char c = advance();
        if (c == '\n') {
            line++;
        }
    }

    private void readIdentifierOrReservedWord() {
        int start = current;
        int tokenLine = line;

        while (!isAtEnd() && isIdentifierPart(peek())) {
            advance();
        }

        String lexeme = source.substring(start, current);

        if (lexeme.length() > 25) {
            errors.add(new LexicalError("identificador excede 25 caracteres", lexeme, tokenLine));
            return;
        }

        TokenType type = TokenType.reservedWord(lexeme);
        tokens.add(new Token(type, lexeme, tokenLine));
    }

    private void readInvalidIdentifier(String message) {
        int start = current;
        int tokenLine = line;

        while (!isAtEnd() && isIdentifierPart(peek())) {
            advance();
        }

        errors.add(new LexicalError(message, source.substring(start, current), tokenLine));
    }

    private void readNumber() {
        int start = current;
        int tokenLine = line;

        while (!isAtEnd() && isDigit(peek())) {
            advance();
        }

        boolean isReal = false;
        int integerDigits = current - start;
        int decimalDigits = 0;

        if (!isAtEnd() && peek() == '.') {
            isReal = true;
            advance();

            int decimalStart = current;
            while (!isAtEnd() && isDigit(peek())) {
                advance();
            }
            decimalDigits = current - decimalStart;

            if (decimalDigits == 0) {
                errors.add(new LexicalError("numero real malformado", source.substring(start, current), tokenLine));
                return;
            }
        }

        String lexeme = source.substring(start, current);

        if (isReal) {
            if (integerDigits > 10) {
                errors.add(new LexicalError("numero real possui mais de 10 digitos antes do ponto", lexeme, tokenLine));
                return;
            }

            if (decimalDigits > 10) {
                errors.add(new LexicalError("numero real possui mais de 10 digitos depois do ponto", lexeme, tokenLine));
                return;
            }
        } else if (integerDigits > 6) {
            errors.add(new LexicalError("numero inteiro possui mais de 6 digitos", lexeme, tokenLine));
            return;
        }

        tokens.add(new Token(TokenType.NUMBER, lexeme, tokenLine));
    }

    private void readSymbol() {
        int tokenLine = line;
        char c = advance();

        switch (c) {
            case '=':
                addToken(match('=') ? TokenType.EQUAL : TokenType.ASSIGN, tokenLine);
                break;
            case '<':
                addToken(match('=') ? TokenType.LESS_EQUAL : TokenType.LESS, tokenLine);
                break;
            case '>':
                addToken(match('=') ? TokenType.GREATER_EQUAL : TokenType.GREATER, tokenLine);
                break;
            case '!':
                if (match('=')) {
                    addToken(TokenType.NOT_EQUAL, tokenLine);
                } else {
                    errors.add(new LexicalError("operador ! invalido, esperado !=", "!", tokenLine));
                }
                break;
            case '/':
                readSlash(tokenLine);
                break;
            case '+':
                tokens.add(new Token(TokenType.PLUS, "+", tokenLine));
                break;
            case '-':
                tokens.add(new Token(TokenType.MINUS, "-", tokenLine));
                break;
            case '*':
                tokens.add(new Token(TokenType.MULTIPLY, "*", tokenLine));
                break;
            case '{':
                tokens.add(new Token(TokenType.OPEN_BRACE, "{", tokenLine));
                break;
            case '}':
                tokens.add(new Token(TokenType.CLOSE_BRACE, "}", tokenLine));
                break;
            case '(':
                tokens.add(new Token(TokenType.OPEN_PAREN, "(", tokenLine));
                break;
            case ')':
                tokens.add(new Token(TokenType.CLOSE_PAREN, ")", tokenLine));
                break;
            case ',':
                tokens.add(new Token(TokenType.COMMA, ",", tokenLine));
                break;
            case ';':
                tokens.add(new Token(TokenType.SEMICOLON, ";", tokenLine));
                break;
            default:
                errors.add(new LexicalError("simbolo invalido", String.valueOf(c), tokenLine));
                break;
        }
    }

    private void readSlash(int tokenLine) {
        if (match('/')) {
            while (!isAtEnd() && peek() != '\n') {
                advance();
            }
            return;
        }

        if (match('*')) {
            readBlockComment(tokenLine);
            return;
        }

        tokens.add(new Token(TokenType.DIVIDE, "/", tokenLine));
    }

    private void readBlockComment(int tokenLine) {
        while (!isAtEnd()) {
            char c = advance();
            if (c == '\n') {
                line++;
            }

            if (c == '*' && match('/')) {
                return;
            }
        }

        errors.add(new LexicalError("comentario de bloco nao fechado", "/*", tokenLine));
    }

    private void addToken(TokenType twoCharType, int tokenLine) {
        tokens.add(new Token(twoCharType, twoCharType.getSymbol(), tokenLine));
    }

    private boolean match(char expected) {
        if (isAtEnd() || source.charAt(current) != expected) {
            return false;
        }
        current++;
        return true;
    }

    private char advance() {
        return source.charAt(current++);
    }

    private char peek() {
        return source.charAt(current);
    }

    private boolean isAtEnd() {
        return current >= source.length();
    }

    private boolean isWhitespace(char c) {
        return c == ' ' || c == '\r' || c == '\t' || c == '\n';
    }

    private boolean isLetter(char c) {
        return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z');
    }

    private boolean isDigit(char c) {
        return c >= '0' && c <= '9';
    }

    private boolean isIdentifierPart(char c) {
        return isLetter(c) || isDigit(c) || c == '_';
    }
}
