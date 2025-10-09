import sys
import argparse
import os
from harm_lexer import HarmLexer
from harm_parser import HarmParser
from harm_interpreter import Interpreter

VERSION = "1.0.0"


def run_file(filename: str) -> int:
    """Run a .harm program from a file."""
    if not os.path.exists(filename):
        print(f"❌ Error: File '{filename}' not found.")
        return 1

    if not filename.endswith(".harm"):
        print("⚠️  Only .harm files can be executed.")
        return 1

    with open(filename, "r", encoding="utf-8") as f:
        code = f.read()

    lexer = HarmLexer(code)
    tokens = lexer.tokenize()
    parser = HarmParser(tokens)
    ast = parser.parse()

    interpreter = Interpreter(ast)
    interpreter.run()
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="harm",
        description="🧠 Harm — a human-readable programming language"
    )
    parser.add_argument("file", nargs="?", help="The .harm file to execute")
    parser.add_argument("--version", "-v", action="store_true", help="Show version and exit")

    args = parser.parse_args()

    # ✅ Show version and exit
    if args.version:
        print(f"Harm Language v{VERSION}")
        sys.exit(0)

    # ✅ If no file provided, show usage
    if not args.file:
        parser.print_help()
        sys.exit(1)

    # ✅ Run the program file
    sys.exit(run_file(args.file))


if __name__ == "__main__":
    main()
