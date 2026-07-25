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
            expression = self.boolean_expression()
            return expression
        elif self.token.value == "not":
            operator = self.token
            self.advance()
            return [operator, self.boolean_expression()]
        elif self.token.type_ == "VAR":
            return self.token
        elif self.token.value in ("+", "-"):
            operator = self.token
            self.advance()
            operand = self.factor() # should i switch this to be self.boolean_expression()?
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

    def conditional_statement(self):
        self.advance()
        condition = self.boolean_expression()

        if self.token.value == "run":
            self.advance()
            action = self.statement()
            return [condition, action]

        elif self.tokens[self.indx-1].value == "run":
            action = self.statement()
            return [condition, action]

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
            self.advance()
            else_action = self.statement()

            return [conditions, actions, else_action]

        return [conditions, actions]

    def while_statement(self):
        self.advance()
        condition = self.boolean_expression()
        if self.token.value == "run":
            self.advance()
            action = self.statement()
            return [condition, action]
        elif self.tokens[self.indx - 1].value == "run":
            action = self.statement()
            return [condition, action]

    def comparison_expression(self):
        left_node = self.expression()

        while self.token.type_ == "COMP_OP":
            operator = self.token
            self.advance()
            right_node = self.expression()
            left_node = [left_node, operator, right_node]

        return left_node

    def boolean_expression(self):
        left_node = self.comparison_expression()

        while self.token.value in ("and", "or"):
            operator = self.token
            self.advance()
            right_node = self.comparison_expression()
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
                right_node = self.boolean_expression()
                return [left_node, operator, right_node]
            
        elif self.token.type_ == "INT" or self.token.type_ == "FLOAT" or self.token.type_ == "VAR" or self.token.value == "(" or self.token.value in ("+", "-") or self.token.value == "not":
            return self.boolean_expression()
        elif self.token.value == "if":
            return [self.token, self.conditional_statements()]
        elif self.token.value == "while":
            return [self.token, self.while_statement()]

    def parse(self):
        return self.statement()

    def advance(self):
        self.indx += 1
        if self.indx < len(self.tokens):
            self.token = self.tokens[self.indx]