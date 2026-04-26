"""
Utility functions for the AI Code Auto-Completer.
"""


def clean_input(code: str) -> str:
    """Strip trailing whitespace while preserving indentation structure."""
    lines = code.rstrip().split("\n")
    # Remove completely empty trailing lines
    while lines and lines[-1].strip() == "":
        lines.pop()
    return "\n".join(lines)


def format_suggestion(original: str, suggestion: str) -> str:
    """Combine original code with the suggestion, separated clearly."""
    if not suggestion:
        return original
    return f"{original}\n{suggestion}"


EXAMPLE_SNIPPETS = {
    "Python - Function": "def fibonacci(n):\n    if n <= 1:\n        return n",
    "Python - Class": "class Calculator:\n    def __init__(self):\n        self.result = 0",
    "Python - Loop": "numbers = [1, 2, 3, 4, 5]\nfor num in numbers:",
    "Python - Import": "import pandas as pd\ndf = pd.read_csv('data.csv')",
    "JavaScript - Function": "function greet(name) {\n    return",
    "HTML - Basic": "<!DOCTYPE html>\n<html>\n<head>\n    <title>",
}
