public class LexicalError {
    private final String message;
    private final String lexeme;
    private final int line;

    public LexicalError(String message, String lexeme, int line) {
        this.message = message;
        this.lexeme = lexeme;
        this.line = line;
    }

    public String getMessage() {
        return message;
    }

    public String getLexeme() {
        return lexeme;
    }

    public int getLine() {
        return line;
    }

    @Override
    public String toString() {
        if (lexeme == null || lexeme.isEmpty()) {
            return "Erro lexico - Linha " + line + " - " + message;
        }
        return "Erro lexico - Linha " + line + " - " + message + ": " + lexeme;
    }
}
