public enum TokenType {
    INT(1, "int"),
    FLOAT(2, "float"),
    RETURN(3, "return"),
    PRINT(4, "print"),
    IF(5, "if"),
    ELSE(6, "else"),
    WHILE(7, "while"),
    ID(8, "ID"),
    NUMBER(9, "NUMBER"),
    PLUS(10, "+"),
    MINUS(11, "-"),
    MULTIPLY(12, "*"),
    DIVIDE(13, "/"),
    ASSIGN(14, "="),
    EQUAL(15, "=="),
    NOT_EQUAL(16, "!="),
    LESS(17, "<"),
    GREATER(18, ">"),
    LESS_EQUAL(19, "<="),
    GREATER_EQUAL(20, ">="),
    OPEN_BRACE(21, "{"),
    CLOSE_BRACE(22, "}"),
    OPEN_PAREN(23, "("),
    CLOSE_PAREN(24, ")"),
    COMMA(25, ","),
    SEMICOLON(26, ";");

    private final int code;
    private final String symbol;

    TokenType(int code, String symbol) {
        this.code = code;
        this.symbol = symbol;
    }

    public int getCode() {
        return code;
    }

    public String getSymbol() {
        return symbol;
    }

    public static TokenType reservedWord(String lexeme) {
        switch (lexeme) {
            case "int":
                return INT;
            case "float":
                return FLOAT;
            case "return":
                return RETURN;
            case "print":
                return PRINT;
            case "if":
                return IF;
            case "else":
                return ELSE;
            case "while":
                return WHILE;
            default:
                return ID;
        }
    }
}
