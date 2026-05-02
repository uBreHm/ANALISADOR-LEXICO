import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;

public class Main {
    public static void main(String[] args) {
        if (args.length != 1) {
            System.out.println("Uso: java Main <arquivo-fonte>");
            return;
        }

        String source;
        try {
            source = new String(Files.readAllBytes(Paths.get(args[0])), StandardCharsets.UTF_8);
        } catch (IOException e) {
            System.out.println("Nao foi possivel ler o arquivo: " + args[0]);
            return;
        }

        Lexer lexer = new Lexer(source);
        LexerResult result = lexer.analyze();

        System.out.println("TOKENS");
        for (Token token : result.getTokens()) {
            System.out.println(token);
        }

        System.out.println();
        System.out.println("ERROS LEXICOS");
        if (result.getErrors().isEmpty()) {
            System.out.println("Nenhum erro lexico encontrado.");
        } else {
            for (LexicalError error : result.getErrors()) {
                System.out.println(error);
            }
        }
    }
}
