class Token:
    def __init__(self, type_, value):
        self.type_ = type_
        self.value = value

    def __repr__(self):
        return f"<{self.type_}>{self.value}"
        # return str(self.value)

class Operator(Token):
    def __init__(self, value):
        super().__init__("OP", value)

class Integer(Token):
    def __init__(self, value):
        super().__init__("INT", int(value))

class Float(Token):
    def __init__(self, value):
        super().__init__("FLOAT", float(value))

class Declaration(Token):
    def __init__(self, value):
        super().__init__("DECL", value)

class Variable(Token):
    def __init__(self, value):
        super().__init__("VAR", value)

class BooleanOp(Token):
    def __init__(self, value):
        super().__init__("BOOL_OP", value)

class ComparisonOp(Token):
    def __init__(self, value):
        super().__init__("COMP_OP", value)

class Boolean(Token):
    def __init__(self, value):
        super().__init__("BOOL", value)

class Conditional(Token):
    def __init__(self, value):
        super().__init__("CONDITIONAL", value)