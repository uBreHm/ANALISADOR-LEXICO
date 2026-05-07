import sys
from lexer import Lexer


def main():
    if len(sys.argv) != 2:
        print("Uso: python main.py <arquivo-fonte>")
        return

    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as file:
            source = file.read()
    except IOError:
        print(f"Nao foi possivel ler o arquivo: {sys.argv[1]}")
        return

    lexer = Lexer(source)
    result = lexer.analyze()

    print("TOKENS")
    for token in result.get_tokens():
        print(token)

    print()
    print("ERROS LEXICOS")
    if not result.get_errors():
        print("Nenhum erro lexico encontrado.")
    else:
        for error in result.get_errors():
            print(error)


if __name__ == "__main__":
    main()
