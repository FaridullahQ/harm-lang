import sys
import os

from harm_lexer import HarmLexer
from harm_parser import (
    HarmParser, Program, Assignment, PrintStatement,
    Literal, Variable, BinaryOp, IfStatement, Condition,
    RepeatStatement, FunctionDef, FunctionCall, ReturnStatement
)

# === Internal control flow to implement `return` ===
class ReturnException(Exception):
    def __init__(self, value):
        super().__init__("Function returned")
        self.value = value


# === Environment with nested scopes ===
class Environment:
    def __init__(self, parent=None):
        self.variables = {}
        self.parent = parent

    def set(self, name, value):
        self.variables[name] = value

    def get(self, name):
        if name in self.variables:
            return self.variables[name]
        if self.parent is not None:
            return self.parent.get(name)
        raise NameError(f"Variable '{name}' is not defined")


class Interpreter:
    def __init__(self, ast):
        self.ast = ast
        self.env = Environment()
        self.functions = {}  # name -> FunctionDef

    # === Entry point ===
    def run(self):
        self.execute_program(self.ast)

    def execute_program(self, program: Program):
        for stmt in program.statements:
            self.execute_statement(stmt)

    # === Dispatcher ===
    def execute_statement(self, stmt):
        if isinstance(stmt, Assignment):
            self.execute_assignment(stmt)
        elif isinstance(stmt, PrintStatement):
            self.execute_print(stmt)
        elif isinstance(stmt, IfStatement):
            self.execute_if(stmt)
        elif isinstance(stmt, RepeatStatement):
            self.execute_repeat(stmt)
        elif isinstance(stmt, FunctionDef):
            self.register_function(stmt)
        elif isinstance(stmt, FunctionCall):
            _ = self.call_function(stmt.name, stmt.args)  # ignore return in statement context
        elif isinstance(stmt, ReturnStatement):
            value = self.evaluate(stmt.value)
            raise ReturnException(value)
        else:
            raise RuntimeError(f"Unknown statement type: {type(stmt)}")

    # === Core statements ===
    def execute_assignment(self, stmt: Assignment):
        value = self.evaluate(stmt.value)
        self.env.set(stmt.name, value)

    def execute_print(self, stmt: PrintStatement):
        value = self.evaluate(stmt.value)
        print(value)

    def execute_if(self, stmt: IfStatement):
        if self.evaluate_condition(stmt.condition):
            for s in stmt.then_block:
                self.execute_statement(s)
        elif stmt.else_block is not None:
            for s in stmt.else_block:
                self.execute_statement(s)

    def execute_repeat(self, stmt: RepeatStatement):
        count_val = int(self.evaluate(stmt.count_expr))
        for _ in range(count_val):
            for s in stmt.body:
                self.execute_statement(s)

    def register_function(self, stmt: FunctionDef):
        self.functions[stmt.name] = stmt

    # === Function calls ===
    def call_function(self, name, arg_exprs):
        if name not in self.functions:
            raise NameError(f"Function '{name}' is not defined")

        func_def = self.functions[name]
        if len(func_def.params) != len(arg_exprs):
            raise TypeError(
                f"Function '{name}' expects {len(func_def.params)} arguments, "
                f"got {len(arg_exprs)}"
            )

        local_env = Environment(parent=self.env)
        for param, arg_expr in zip(func_def.params, arg_exprs):
            local_env.set(param, self.evaluate(arg_expr))

        old_env = self.env
        self.env = local_env

        result = None
        try:
            for s in func_def.body:
                self.execute_statement(s)
        except ReturnException as re:
            result = re.value
        finally:
            self.env = old_env

        return result

    # === Expression evaluation ===
    def evaluate(self, expr):
        if isinstance(expr, Literal):
            return expr.value

        if isinstance(expr, Variable):
            return self.env.get(expr.name)

        if isinstance(expr, BinaryOp):
            left = self.evaluate(expr.left)
            right = self.evaluate(expr.right)

            # Try numeric first
            try:
                l = float(left)
                r = float(right)
                return self.apply_numeric_op(expr.op, l, r)
            except (ValueError, TypeError):
                if expr.op in ["PLUS", "PLUS_SYM"]:
                    return str(left) + str(right)
                raise RuntimeError(f"Operator {expr.op} not valid for non-numeric values")

        if isinstance(expr, FunctionCall):
            return self.call_function(expr.name, expr.args)

        raise RuntimeError(f"Cannot evaluate expression of type: {type(expr)}")

    def apply_numeric_op(self, op, left, right):
        if op in ["PLUS", "PLUS_SYM"]:
            return left + right
        if op in ["MINUS", "MINUS_SYM"]:
            return left - right
        if op in ["MULTIPLY", "TIMES_SYM", "TIMES_WORD"]:
            return left * right
        if op in ["DIVIDED_BY", "DIVIDE_SYM"]:
            return left / right
        raise RuntimeError(f"Unknown numeric operator: {op}")

    def evaluate_condition(self, cond: Condition):
        left_val = float(self.evaluate(cond.left))
        right_val = float(self.evaluate(cond.right))
        if cond.op == "GREATER_THAN":
            return left_val > right_val
        if cond.op == "LESS_THAN":
            return left_val < right_val
        if cond.op == "EQUAL_TO":
            return left_val == right_val
        raise RuntimeError(f"Unknown comparison operator: {cond.op}")


# === CLI runner ===
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python harm_interpreter.py <filename.harm>")
        sys.exit(1)

    filename = sys.argv[1]
    if not os.path.exists(filename):
        print(f"❌ Error: File '{filename}' not found.")
        sys.exit(1)

    with open(filename, "r", encoding="utf-8") as f:
        code = f.read()

    lexer = HarmLexer(code)
    tokens = lexer.tokenize()

    parser = HarmParser(tokens)
    ast = parser.parse()

    interpreter = Interpreter(ast)
    interpreter.run()
