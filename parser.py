import token_

EOF = token_.Token("EOF", "")

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.indx = 0
        self.token = self.tokens[0] if self.tokens else EOF

    def peek(self):
        index = self.indx + 1
        return self.tokens[index] if index < len(self.tokens) else EOF

    def factor(self):
        token = self.token
        if token.type_ in ("INT", "FLOAT", "VAR"):
            self.advance()
            return token
        elif token.value == "(":
            self.advance()
            expression = self.boolean_expression()
            if self.token.value != ")":
                raise SyntaxError("expected ')'")
            self.advance()
            return expression
        elif token.value in ("+", "-"):
            self.advance()
            return [token, self.factor()]

        if token.type_ == "EOF":
            raise SyntaxError("unexpected end of input")

        raise SyntaxError(f"unexpected token {token.value!r}")

    def term(self):
        left_node = self.factor()

        while self.token.value in ("*", "/"):
            operator = self.token
            self.advance()
            left_node = [left_node, operator, self.factor()]

        return left_node

    def expression(self):
        left_node = self.term()

        while self.token.value in ("+", "-"):
            operator = self.token
            self.advance()
            left_node = [left_node, operator, self.term()]

        return left_node

    def comparison_expression(self):
        left_node = self.expression()

        if self.token.type_ == "COMP_OP":
            operator = self.token
            self.advance()
            right_node = self.expression()
            if self.token.type_ == "COMP_OP":
                raise SyntaxError("chained comparisons are not supported; use 'and'")
            return [left_node, operator, right_node]

        return left_node

    def not_expression(self):
        if self.token.value == "not":
            operator = self.token
            self.advance()
            return [operator, self.not_expression()]

        return self.comparison_expression()

    def and_expression(self):
        left_node = self.not_expression()

        while self.token.value == "and":
            operator = self.token
            self.advance()
            left_node = [left_node, operator, self.not_expression()]

        return left_node

    def boolean_expression(self):
        left_node = self.and_expression()

        while self.token.value == "or":
            operator = self.token
            self.advance()
            left_node = [left_node, operator, self.and_expression()]

        return left_node

    def conditional_statement(self):
        keyword = self.token
        self.advance()
        condition = self.boolean_expression()

        if self.token.value != "run":
            raise SyntaxError(f"expected 'run' after the {keyword.value} condition")
        self.advance()

        return [condition, self.statement()]

    def conditional_statements(self):
        conditions = []
        actions = []
        if_statement = self.conditional_statement()

        conditions.append(if_statement[0])
        actions.append(if_statement[1])

        while self.token.value == "elif":
            if_statement = self.conditional_statement()
            conditions.append(if_statement[0])
            actions.append(if_statement[1])

        if self.token.value == "else":
            self.advance()
            if self.token.value == "run":
                self.advance()
            return [conditions, actions, self.statement()]

        return [conditions, actions]

    def while_statement(self):
        self.advance()
        condition = self.boolean_expression()

        if self.token.value != "run":
            raise SyntaxError("expected 'run' after the while condition")
        self.advance()

        return [condition, self.statement()]

    def statement(self):
        if self.token.type_ == "DECL":
            self.advance()
            if self.token.type_ != "VAR":
                raise SyntaxError("expected a variable name after 'let'")
            left_node = self.token
            self.advance()
            if self.token.value != "=":
                raise SyntaxError("expected '=' after the variable name")
            operator = self.token
            self.advance()
            return [left_node, operator, self.boolean_expression()]

        if self.token.type_ == "VAR" and self.peek().value == "=":
            left_node = self.token
            self.advance()
            operator = self.token
            self.advance()
            return [left_node, operator, self.boolean_expression()]

        if self.token.value == "if":
            return [self.token, self.conditional_statements()]

        if self.token.value == "while":
            return [self.token, self.while_statement()]

        if self.token.type_ in ("INT", "FLOAT", "VAR") or self.token.value in ("(", "+", "-", "not"):
            return self.boolean_expression()

        if self.token.type_ == "EOF":
            raise SyntaxError("unexpected end of input")

        raise SyntaxError(f"unexpected token {self.token.value!r}")

    def parse(self):
        tree = self.statement()

        if self.token.type_ != "EOF":
            raise SyntaxError(f"unexpected token {self.token.value!r}")

        return tree

    def advance(self):
        self.indx += 1
        self.token = self.tokens[self.indx] if self.indx < len(self.tokens) else EOF
