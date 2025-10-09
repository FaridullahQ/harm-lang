from harm_lexer import HarmLexer, Token

# === AST Node Classes ===

class Program:
    def __init__(self, statements):
        self.statements = statements

class Assignment:
    def __init__(self, name, value):
        self.name = name
        self.value = value

class PrintStatement:
    def __init__(self, value):
        self.value = value

class Literal:
    def __init__(self, value):
        self.value = value

class Variable:
    def __init__(self, name):
        self.name = name

class BinaryOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class Condition:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class IfStatement:
    def __init__(self, condition, then_block, else_block=None):
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block

class RepeatStatement:
    def __init__(self, count_expr, body):
        self.count_expr = count_expr
        self.body = body

class FunctionDef:
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

class FunctionCall:
    def __init__(self, name, args):
        self.name = name
        self.args = args

class ReturnStatement:
    def __init__(self, value):
        self.value = value


# === Parser ===

class HarmParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self._function_depth = 0  # track scope depth for 'return'

    def current(self):
        return self.tokens[self.pos]

    def eat(self, token_type=None):
        tok = self.current()
        if token_type and tok.type != token_type:
            raise SyntaxError(f"Expected {token_type}, got {tok.type}")
        self.pos += 1
        return tok

    def parse(self):
        statements = []
        while self.current().type != "EOF":
            if self.current().type == "NEWLINE":
                self.eat("NEWLINE")
                continue
            statements.append(self.statement())
        return Program(statements)

    # === Statement dispatcher ===
    def statement(self):
        tok = self.current()

        if tok.type == "LET":
            return self.assignment()
        elif tok.type == "SAY":
            return self.print_statement()
        elif tok.type == "IF":
            return self.if_statement()
        elif tok.type == "REPEAT":
            return self.repeat_statement()
        elif tok.type == "DEFINE_FUNC":
            return self.function_def()
        elif tok.type == "CALL":
            return self.function_call()
        elif tok.type == "RETURN":
            return self.return_statement()

        # Auto-print any standalone expression (number/string/parenthesized)
        if tok.type in ["NUMBER", "STRING", "LPAREN"]:
            expr = self.expression()
            return PrintStatement(expr)

        # Identifier-leading line could be a function call (natural) or
        # a variable-only line we treat as print variable (for convenience).
        if tok.type == "IDENTIFIER":
            return self.possible_function_call_or_print()

        raise SyntaxError(f"Unexpected token: {tok.type}")

    # === Expressions ===
    # expression -> term ( ( + | - | PLUS | MINUS ) term )*
    def expression(self):
        left = self.term()
        while self.current().type in ["PLUS", "PLUS_SYM", "MINUS", "MINUS_SYM"]:
            op = self.eat(self.current().type)
            right = self.term()
            left = BinaryOp(left, op.type, right)
        return left

    # term -> factor ( ( TIMES_WORD | * | DIVIDED_BY | / ) factor )*
    def term(self):
        left = self.factor()
        while self.current().type in ["TIMES_WORD", "TIMES_SYM", "DIVIDED_BY", "DIVIDE_SYM"]:
            op = self.eat(self.current().type)
            right = self.factor()
            left = BinaryOp(left, op.type, right)
        return left

    # factor -> NUMBER | STRING | IDENTIFIER (args?) | ( expression )
    # Natural calls look like: add 5 and 10
    def factor(self):
        tok = self.current()

        if tok.type == "NUMBER":
            self.eat("NUMBER")
            return Literal(tok.value)

        if tok.type == "STRING":
            self.eat("STRING")
            return Literal(tok.value)

        if tok.type == "IDENTIFIER":
            name = self.eat("IDENTIFIER").value

            # If what follows can start an expression, parse it as a natural call:
            # (NUMBER | STRING | IDENTIFIER | LPAREN)
            if self.current().type in ["NUMBER", "STRING", "IDENTIFIER", "LPAREN"]:
                args = [self.expression()]
                while self.current().type == "AND":
                    self.eat("AND")
                    args.append(self.expression())
                return FunctionCall(name, args)

            # Otherwise, just a variable reference
            return Variable(name)

        if tok.type == "LPAREN":
            self.eat("LPAREN")
            expr = self.expression()
            self.eat("RPAREN")
            return expr

        raise SyntaxError(f"Unexpected token in expression: {tok.type}")

    # === Assignment ===
    def assignment(self):
        self.eat("LET")
        name_tok = self.eat("IDENTIFIER")
        self.eat("BE")
        value = self.expression()
        return Assignment(name_tok.value, value)

    # === Print ===
    def print_statement(self):
        self.eat("SAY")
        value = self.expression()
        return PrintStatement(value)

    # === If / Else ===
    def if_statement(self):
        self.eat("IF")
        cond = self.condition()
        self.eat("THEN")

        # optional leading newlines
        while self.current().type == "NEWLINE":
            self.eat("NEWLINE")

        then_block = []
        while self.current().type not in ["ELSE", "OTHERWISE", "END", "EOF"]:
            if self.current().type == "NEWLINE":
                self.eat("NEWLINE")
                continue
            then_block.append(self.statement())

        else_block = None
        if self.current().type in ["ELSE", "OTHERWISE"]:
            self.eat(self.current().type)
            while self.current().type == "NEWLINE":
                self.eat("NEWLINE")
            else_block = []
            while self.current().type not in ["END", "EOF"]:
                if self.current().type == "NEWLINE":
                    self.eat("NEWLINE")
                    continue
                else_block.append(self.statement())

        self.eat("END")
        return IfStatement(cond, then_block, else_block)

    def condition(self):
        left = self.expression()
        self.eat("IS")
        comp = self.current()
        if comp.type not in ["GREATER_THAN", "LESS_THAN", "EQUAL_TO"]:
            raise SyntaxError(f"Expected comparison operator, got {comp.type}")
        op_type = comp.type
        self.eat(comp.type)
        right = self.expression()
        return Condition(left, op_type, right)

    # === Repeat Loop ===
    # repeat <expr> times
    def repeat_statement(self):
        self.eat("REPEAT")
        count_expr = self.expression()
        self.eat("TIMES")  # loop keyword (distinct from TIMES_WORD operator)
        while self.current().type == "NEWLINE":
            self.eat("NEWLINE")

        body = []
        while self.current().type != "END":
            if self.current().type == "NEWLINE":
                self.eat("NEWLINE")
                continue
            body.append(self.statement())

        self.eat("END")
        return RepeatStatement(count_expr, body)

    # === Function Definition ===
    # define a function called <IDENTIFIER> (with inputs a and b)?
    def function_def(self):
        self.eat("DEFINE_FUNC")
        name_tok = self.eat("IDENTIFIER")

        params = []
        if self.current().type == "WITH_INPUTS":
            self.eat("WITH_INPUTS")
            params.append(self.eat("IDENTIFIER").value)
            while self.current().type == "AND":
                self.eat("AND")
                params.append(self.eat("IDENTIFIER").value)

        # body
        self._function_depth += 1
        while self.current().type == "NEWLINE":
            self.eat("NEWLINE")

        body = []
        while self.current().type != "END":
            if self.current().type == "NEWLINE":
                self.eat("NEWLINE")
                continue
            body.append(self.statement())

        self._function_depth -= 1
        self.eat("END")
        return FunctionDef(name_tok.value, params, body)

    # === Explicit CALL-style function call (optional syntax) ===
    def function_call(self):
        # If you support 'call foo with 1 and 2', keep this.
        # If not used, you can remove this method + token.
        self.eat("CALL")
        name_tok = self.eat("IDENTIFIER")
        args = []
        if self.current().type == "WITH":
            self.eat("WITH")
            args.append(self.expression())
            while self.current().type == "AND":
                self.eat("AND")
                args.append(self.expression())
        return FunctionCall(name_tok.value, args)

    # === Return ===
    def return_statement(self):
        if self._function_depth <= 0:
            raise SyntaxError("Return can only be used inside a function")
        self.eat("RETURN")
        value = self.expression()
        return ReturnStatement(value)

    # === Identifier-leading statement ===
    # Could be a natural function call (foo 1 and 2) or a print of a variable name
    def possible_function_call_or_print(self):
        name_tok = self.eat("IDENTIFIER")

        # If next token can start an expression, parse arguments as a natural call
        if self.current().type in ["NUMBER", "STRING", "IDENTIFIER", "LPAREN"]:
            args = [self.expression()]
            while self.current().type == "AND":
                self.eat("AND")
                args.append(self.expression())
            return FunctionCall(name_tok.value, args)

        # Otherwise, just print the variable
        return PrintStatement(Variable(name_tok.value))
