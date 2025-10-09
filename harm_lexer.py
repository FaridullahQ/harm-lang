import re

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value

    def __repr__(self):
        return f"{self.type}:{self.value}"


class HarmLexer:
    def __init__(self, code):
        self.code = code

    def tokenize(self):
        token_specification = [
            # === Literals ===
            ("NUMBER",       r"\d+"),
            ("STRING",       r"\".*?\""),

            # === Variable & control ===
            ("LET",          r"let"),
            ("BE",           r"be"),
            ("SAY",          r"say"),
            ("IF",           r"if"),
            ("THEN",         r"then"),
            ("ELSE",         r"else"),
            ("OTHERWISE",    r"otherwise"),
            ("END",          r"end"),
            ("IS",           r"is"),

            # === Comparisons ===
            ("GREATER_THAN", r"greater\s+than"),
            ("LESS_THAN",    r"less\s+than"),
            ("EQUAL_TO",     r"equal\s+to"),

            # === Loop keywords ===
            ("REPEAT",       r"repeat"),
            ("TIMES",        r"times"),

            # === Function keywords ===
            ("DEFINE_FUNC",  r"define\s+a\s+function\s+called"),
            ("WITH_INPUTS",  r"with\s+inputs"),
            ("CALL",         r"call"),

            # === Operators (word-based) ===
            ("PLUS",         r"plus"),
            ("MINUS",        r"minus"),
            # ✅ Unified multiplication keywords to TIMES_WORD
            ("TIMES_WORD",   r"times|multiply|multiplied\s+by"),
            ("DIVIDED_BY",   r"divided\s+by"),

            # === Operators (symbolic) ===
            ("PLUS_SYM",     r"\+"),
            ("MINUS_SYM",    r"-"),
            ("TIMES_SYM",    r"\*"),
            ("DIVIDE_SYM",   r"/"),

            # === Parentheses ===
            ("LPAREN",       r"\("),
            ("RPAREN",       r"\)"),

            # === Function/variable identifiers ===
            ("WITH",         r"with"),
            ("AND",          r"and"),
            ("RETURN",       r"return"),
            ("IDENTIFIER",   r"[A-Za-z_][A-Za-z0-9_]*"),

            # === Others ===
            ("NEWLINE",      r"\n"),
            ("SKIP",         r"[ \t]+"),
            ("COMMENT",      r"#.*"),  # ✅ Support for comments
            ("MISMATCH",     r"."),    # Catch-all for unexpected characters
        ]

        tok_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_specification)
        tokens = []

        for mo in re.finditer(tok_regex, self.code):
            kind = mo.lastgroup
            value = mo.group()

            if kind == "NUMBER":
                value = int(value)
            elif kind == "STRING":
                value = value.strip('"')
            elif kind in ["SKIP", "COMMENT"]:
                continue
            elif kind == "MISMATCH":
                raise SyntaxError(f"Unexpected character: {value}")

            tokens.append(Token(kind, value))

        tokens.append(Token("EOF", None))
        return tokens
