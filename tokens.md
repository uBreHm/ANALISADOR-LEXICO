# Tabela de Tokens

Como os PDFs enviados informam os simbolos, mas nao apresentam uma tabela numerica oficial legivel, esta implementacao documenta e utiliza a tabela abaixo.

| Codigo | Token | Descricao |
| --- | --- | --- |
| 1 | int | Palavra reservada para tipo inteiro |
| 2 | float | Palavra reservada para tipo real |
| 3 | return | Palavra reservada de retorno |
| 4 | print | Palavra reservada de saida |
| 5 | if | Palavra reservada condicional |
| 6 | else | Palavra reservada alternativa |
| 7 | while | Palavra reservada de repeticao |
| 8 | ID | Identificador |
| 9 | NUMBER | Numero inteiro ou real |
| 10 | + | Operador de soma |
| 11 | - | Operador de subtracao |
| 12 | * | Operador de multiplicacao |
| 13 | / | Operador de divisao |
| 14 | = | Atribuicao |
| 15 | == | Igualdade |
| 16 | != | Diferenca |
| 17 | < | Menor que |
| 18 | > | Maior que |
| 19 | <= | Menor ou igual |
| 20 | >= | Maior ou igual |
| 21 | { | Abre chave |
| 22 | } | Fecha chave |
| 23 | ( | Abre parenteses |
| 24 | ) | Fecha parenteses |
| 25 | , | Virgula |
| 26 | ; | Ponto e virgula |

# Regras Lexicas Implementadas

Identificadores podem conter letras, digitos e subtraco, mas nao podem iniciar com subtraco e possuem limite de 25 caracteres.

Numeros inteiros possuem limite de 6 digitos. Numeros reais usam ponto decimal e possuem limite de 10 digitos antes do ponto e 10 depois do ponto.

Comentarios de linha comecam com `//`. Comentarios de bloco usam `/*` e `*/`.
