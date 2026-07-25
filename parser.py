class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.indx = 0
        self.token = self.tokens[self.indx]

    def factor(self):
        if self.token.type_ == "INT" or self.token.type_ == "FLOAT":
            return self.token
        elif self.token.value == "(":
            self.advance()
            expression = self.expression()
            return expression
        elif self.token.type_ == "VAR":
            return self.token
        elif self.token.value in ("+", "-"):
            operator = self.token
            self.advance()
            operand = self.factor()
            return [operator, operand]

    def term(self):
        left_node = self.factor()
        self.advance()

        while self.token.value in ("*", "/"):
            operator = self.token
            self.advance()
            right_node = self.factor()
            self.advance()
            left_node = [left_node, operator, right_node]

        return left_node

    def expression(self):
        left_node = self.term()

        while self.token.value in ("+", "-"):
            operator = self.token
            self.advance()
            right_node = self.term()
            left_node = [left_node, operator, right_node]

        return left_node

    def statement(self):
        if self.token.type_ == "DECL":
            self.advance()
            left_node = self.token
            self.advance()
            if self.token.value == "=":
                operator = self.token
                self.advance()
                right_node = self.expression()
                return [left_node, operator, right_node]
            
        elif self.token.type_ == "INT" or self.token.type_ == "FLOAT" or self.token.type_ == "VAR" or self.token.value == "(" or self.token.value in ("+", "-"):
            return self.expression()

    def parse(self):
        return self.statement()

    def advance(self):
        self.indx += 1
        if self.indx < len(self.tokens):
            self.token = self.tokens[self.indx]