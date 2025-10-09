from setuptools import setup

setup(
    name="harm-lang",
    version="1.0.0",
    description="Harm: a human-readable, English-like programming language implemented in Python.",
    py_modules=["harm_cli", "harm_lexer", "harm_parser", "harm_interpreter"],
    entry_points={
        "console_scripts": [
            "harm = harm_cli:main",
        ],
    },
    python_requires=">=3.8",
)
