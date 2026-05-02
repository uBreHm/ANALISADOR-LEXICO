# Analisador Lexico

Implementacao em Java do analisador lexico baseado nos documentos da primeira etapa e no automato da E2.

## Como Compilar

E necessario ter o JDK instalado e o comando `javac` disponivel no PATH.

Execute no diretorio do projeto:

```bash
javac -d bin src/*.java
```

## Como Executar

```bash
java -cp bin Main exemplos/exemplo1_valido.txt
```

Outros exemplos:

```bash
java -cp bin Main exemplos/exemplo2_valido.txt
java -cp bin Main exemplos/exemplo3_erros.txt
```

## Saida

O analisador imprime cada token com codigo, lexema e linha:

```txt
Token: 1 - Lexema: int - Linha: 1
Token: 8 - Lexema: main - Linha: 1
```

Erros lexicos sao exibidos ao final:

```txt
Erro lexico - Linha 2 - identificador excede 25 caracteres: quantidade_total_de_estoque
```

## Observacao Sobre Codigos

Os documentos enviados descrevem os simbolos da linguagem e o automato, mas nao mostram uma tabela numerica oficial legivel. Por isso, a tabela usada esta documentada em `tokens.md`.
