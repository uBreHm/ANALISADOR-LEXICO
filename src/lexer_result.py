class LexerResult:
    def __init__(self, tokens, errors):
        self.tokens = tokens
        self.errors = errors

    def get_tokens(self):
        return self.tokens

    def get_errors(self):
        return self.errors
