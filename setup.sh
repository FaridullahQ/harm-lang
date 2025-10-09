#!/bin/bash
echo "🚀 Setting up Harm Programming Language Environment..."

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt

echo "✅ Setup complete!"
echo "Run your program with:"
echo "python harm_interpreter.py test_program.harm"
