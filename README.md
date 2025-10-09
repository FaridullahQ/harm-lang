📄 Proposed Final README.md (v1.0.0)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)]()

# 🧠 Harm Programming Language — v1.0.0

**Harm** is a human-readable, English-like programming language built in Python.  
It aims to make programming feel like writing natural language — ideal for **beginners, educators, and rapid prototyping**, while still powerful enough for real-world scripting.

---

## ✨ Features

- ✅ **English-like syntax** — code reads like plain English  
- ✅ **Variables, math, and expressions**  
- ✅ **Conditionals (`if` / `else`)**  
- ✅ **Repeat loops**  
- ✅ **User-defined functions** with return values  
- ✅ **Function calls** with natural-language syntax  
- ✅ **Auto-print** for standalone expressions  
- ✅ **Nested function calls** and composable expressions  

---

## 📁 Project Structure



myproject/
├─ harm_lexer.py # Tokenizer (turns code into tokens)
├─ harm_parser.py # Parser (builds the AST)
├─ harm_interpreter.py # Interpreter (executes the program)
├─ harm_cli.py # Command-line interface
├─ examples/ # Example Harm programs
│ └─ allahu_akbar.harm
├─ README.md
└─ pyproject.toml

---

## 🚀 Installation

1. **Clone the project and create a virtual environment** (recommended):

```bash
git clone https://github.com/yourusername/harm-lang.git
cd harm-lang
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows


Install in editable mode:

pip install -e .


Check the CLI:

python harm_cli.py --version 
# Harm Language v1.0.0

▶️ Running a Program
📂 Run a .harm file from the CLI:
harm examples/allahu_akbar.harm


✅ Expected output:

Allahu-Akbar


Or run it directly with Python:

python harm_cli.py examples/allahu_akbar.harm

🪄 Basic Syntax
📦 Variables
let name be "Alice"
let age be 25

say "Hello " plus name
say "You are " plus age


✅ Output:

Hello Alice
You are 25

➕ Expressions (Auto-Printed)
5 plus 10
20 multiply 2
"Concatenated " plus "text!"


✅ Output:

15
40
Concatenated text!

🔀 Conditionals
if age is greater than 18 then
    say "You are an adult."
else
    say "You are a minor."
end


✅ Output:

You are an adult.

🔁 Loops
repeat 3 times
    say "This message repeats!"
end


✅ Output:

This message repeats!
This message repeats!
This message repeats!

🧩 Functions
✏️ Define a function
define a function called add with inputs a and b
    return a plus b
end

📞 Call a function
let total be add 5 and 10
say "Total: " plus total


✅ Output:

Total: 15

🧪 Full Example
let year be 2025

if year is greater than 2020 then
    say "We are in the future!"
else
    say "We are in the past!"
end

repeat 3 times
    say "Counting..."
end

define a function called add with inputs a and b
    return a plus b
end

let total be add 2 and 3
say "The sum is " plus total


✅ Output:

We are in the future!
Counting...
Counting...
Counting...
The sum is 5

📊 Example: Calculator Program
let num1 be 15
let num2 be 5

say "📊 Basic Calculator Starting..."
say "Numbers: " plus num1 plus " and " plus num2

define a function called add_numbers with inputs a and b
    return a plus b
end

define a function called subtract_numbers with inputs a and b
    return a minus b
end

define a function called multiply_numbers with inputs a and b
    return a times b
end

define a function called divide_numbers with inputs a and b
    if b is equal to 0 then
        say "❌ Cannot divide by zero!"
        return 0
    else
        return a divided by b
    end
end

let sum be add_numbers num1 and num2
let difference be subtract_numbers num1 and num2
let product be multiply_numbers num1 and num2
let quotient be divide_numbers num1 and num2

say "✅ The sum is: " plus sum
say "✅ The difference is: " plus difference
say "✅ The product is: " plus product
say "✅ The quotient is: " plus quotient


✅ Output:

📊 Basic Calculator Starting...
Numbers: 15 and 5
✅ The sum is: 20
✅ The difference is: 10
✅ The product is: 75
✅ The quotient is: 3

🛠️ Roadmap (v1.1+)

🚀 Planned enhancements:

✍️ ask syntax for user input

🔁 Lists and for each iteration

📦 File imports and modularity

🧰 Better error reporting (with line numbers)

📚 Built-in functions for strings, numbers, and collections

🐍 Optional Python integration (import native modules)

🧑‍💻 Author

Built with ❤️ in Python 3.13 by Faridullah Qaderi
Language design, interpreter, and parser developed from scratch.

📜 License

This project is licensed under the MIT License — free to use, modify, and share.

🌟 Harm — Because programming should feel like speaking.