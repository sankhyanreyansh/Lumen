from lexer import Lexer
from parser import Parser
from interpreter import Interpreter
from data import Data

data = Data()

while True:
    try:
        text = input(">>> ")
    except (EOFError, KeyboardInterrupt):
        print()
        break
    if text.strip() == "exit":
        break
    if not text.strip():
        continue

    try:
        tokenizer = Lexer(text)
        tokens = tokenizer.tokenize()

        parser = Parser(tokens)
        tree = parser.parse()

        interpreter = Interpreter(tree, data)
        result = interpreter.interpret()
        if result is not None: print(result)
    except Exception as e:
        print(f"error: {e}")
