"""
Pacote do Analisador Léxico em Python
"""

from token_type import TokenType
from token import Token
from lexical_error import LexicalError
from lexer_result import LexerResult
from lexer import Lexer

__all__ = ['TokenType', 'Token', 'LexicalError', 'LexerResult', 'Lexer']
