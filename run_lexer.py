#!/usr/bin/env python3
"""
Script auxiliar para executar o analisador léxico a partir do diretório raiz do projeto.
Uso: python run_lexer.py <arquivo-fonte>
"""

import sys
import os

# Adiciona o diretório src ao path para importar os módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from lexer import Lexer


def main():
    if len(sys.argv) != 2:
        print("Uso: python run_lexer.py <arquivo-fonte>")
        print("\nExemplo: python run_lexer.py exemplos/exemplo1_valido.txt")
        return

    arquivo = sys.argv[1]

    try:
        with open(arquivo, 'r', encoding='utf-8') as file:
            source = file.read()
    except IOError:
        print(f"Nao foi possivel ler o arquivo: {arquivo}")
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
