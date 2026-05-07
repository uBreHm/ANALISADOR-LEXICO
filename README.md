# Analisador Léxico

Implementação de um analisador léxico em Python.

## Como Executar

Certifique-se de ter Python 3 instalado. Não há dependências externas.

```bash
python run_lexer.py exemplos/exemplo1_valido.txt
```

## Exemplos

```bash
python run_lexer.py exemplos/exemplo1_valido.txt
python run_lexer.py exemplos/exemplo2_valido.txt
python run_lexer.py exemplos/exemplo3_erros.txt
```

## Saída

O analisador imprime cada token com código, lexema e linha:

```txt
TOKENS
Token: 1 - Lexema: int - Linha: 1
Token: 8 - Lexema: main - Linha: 1
```

Erros léxicos são exibidos ao final:

```txt
ERROS LEXICOS
Erro lexico - Linha 2 - identificador excede 25 caracteres: quantidade_total_de_estoque
```

## Estrutura

- `src/token_type.py` - Tipos de token
- `src/token.py` - Classe Token
- `src/lexical_error.py` - Classe LexicalError
- `src/lexer_result.py` - Resultado da análise
- `src/lexer.py` - Motor do analisador
- `src/main.py` - Programa principal
- `exemplos/` - Arquivos de teste

