import token_
 
class Interpreter:
    def __init__(self, tree, data):
        self.tree = tree
        self.data = data

    def read_variable(self, name):
        return self.data.read(name)

    def compute_binary(self, left_node, operator, right_node):
        if operator.value == "=":
            left_node.type_ = f"VAR({right_node.type_})"
            self.data.write(left_node, right_node)
            return self.data.read_all()

        output = None
        if operator.value == "+":
            output = left_node.value + right_node.value
        elif operator.value == "-":
            output = left_node.value - right_node.value
        elif operator.value == "*":
            output = left_node.value * right_node.value
        elif operator.value == "/":
            return token_.Float(left_node.value / right_node.value)

        return token_.Float(output) if left_node.type_ == "FLOAT" or right_node.type_ == "FLOAT" else token_.Integer(output)

    def interpret(self, tree=None):
        if tree is None:
            tree = self.tree

        left_node = tree[0]
        if isinstance(left_node, list):
            left_node = self.interpret(left_node)
        elif left_node.type_.startswith("VAR") and tree[1].value != "=":
            left_node = self.read_variable(left_node.value)

        right_node = tree[2]
        if isinstance(right_node, list):
            right_node = self.interpret(right_node)
        elif right_node.type_.startswith("VAR"):
            right_node = self.read_variable(right_node.value)

        operator = tree[1]

        return self.compute_binary(left_node, operator, right_node)