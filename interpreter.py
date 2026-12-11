import token_
 
class Interpreter:
    def __init__(self, tree, data):
        self.tree = tree
        self.data = data

    def read_var_value(self, var_name):
        return self.data.read(var_name)

    def compute_binary(self, left_node, operator, right_node):
        if operator.value == "=":
            self.data.write(left_node, right_node)
            return

        output = None
        if operator.value == "+":
            output = left_node.value + right_node.value
        elif operator.value == "-":
            output = left_node.value - right_node.value
        elif operator.value == "*":
            output = left_node.value * right_node.value
        elif operator.value == "/":
            return token_.Float(left_node.value / right_node.value)
        elif operator.value == ">":
            return token_.Boolean(left_node.value > right_node.value)
        elif operator.value == "<":
            return token_.Boolean(left_node.value < right_node.value)
        elif operator.value == ">=":
            return token_.Boolean(left_node.value >= right_node.value)
        elif operator.value == "<=":
            return token_.Boolean(left_node.value <= right_node.value)
        elif operator.value == "==":
            return token_.Boolean(left_node.value == right_node.value)
        elif operator.value == "!=":
            return token_.Boolean(left_node.value != right_node.value)
        elif operator.value == "and":
            return token_.Boolean(bool(left_node.value) and bool(right_node.value))
        elif operator.value == "or":
            return token_.Boolean(bool(left_node.value) or bool(right_node.value))

        return token_.Float(output) if left_node.type_ == "FLOAT" or right_node.type_ == "FLOAT" else token_.Integer(output)

    def compute_unary(self, operator, operand):
        if operand.type_ == "VAR":
            operand = self.read_var_value(operand.value)
            
        if operator.value == "+":
            return operand
        elif operator.value == "-":
            return token_.Float(-operand.value) if operand.type_ == "FLOAT" else token_.Integer(-operand.value)
        elif operator.value == "not":
            return token_.Boolean(not bool(operand.value))

    def interpret(self, tree=None):
        if tree is None:
            tree = self.tree

        if isinstance(tree, list):
            if isinstance(tree[0], token_.Reserved):
                if tree[0].value == "if":
                    for i, condition in enumerate(tree[1][0]):
                        evaluation = self.interpret(condition)
                        if bool(evaluation.value):
                            return self.interpret(tree[1][1][i])

                    if len(tree[1]) == 3:
                        return self.interpret(tree[1][2])
                    else:
                        return

                elif tree[0].value == "while":
                    condition = self.interpret(tree[1][0])
                    while bool(condition.value):
                        self.interpret(tree[1][1])
                        condition = self.interpret(tree[1][0])
                    return

        if isinstance(tree, list) and len(tree) == 2:
            operator = tree[0]
            operand = self.interpret(tree[1])
            return self.compute_unary(operator, operand)
        
        elif not isinstance(tree, list):
            return self.read_var_value(tree.value) if tree.type_ == "VAR" else tree
        
        else:
            left_node = tree[0]
            if isinstance(left_node, list):
                left_node = self.interpret(left_node)
            elif left_node.type_ == "VAR" and tree[1].value != "=":
                left_node = self.read_var_value(left_node.value)

            operator = tree[1]

            if operator.value == "and" and not bool(left_node.value):
                return token_.Boolean(False)
            elif operator.value == "or" and bool(left_node.value):
                return token_.Boolean(True)

            right_node = tree[2]
            if isinstance(right_node, list):
                right_node = self.interpret(right_node)
            elif right_node.type_ == "VAR":
                right_node = self.read_var_value(right_node.value)

            return self.compute_binary(left_node, operator, right_node)
