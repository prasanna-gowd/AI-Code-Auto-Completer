"""
Utility functions for the AI Code Auto-Completer.
"""

import re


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


# ── Code Analysis Engine ─────────────────────────────────────
# Detects patterns in input & suggestion to explain WHY the AI
# generated that particular code.

def _detect_input_patterns(code: str) -> dict:
    """Analyze the input code and detect what patterns are present."""
    patterns = {
        "has_function_def": bool(re.search(r'\bdef\s+\w+\s*\(', code)),
        "has_class_def": bool(re.search(r'\bclass\s+\w+', code)),
        "has_if_statement": bool(re.search(r'\bif\s+', code)),
        "has_for_loop": bool(re.search(r'\bfor\s+\w+\s+in\s+', code)),
        "has_while_loop": bool(re.search(r'\bwhile\s+', code)),
        "has_return": bool(re.search(r'\breturn\b', code)),
        "has_import": bool(re.search(r'\b(import|from)\s+', code)),
        "has_list": bool(re.search(r'\[.*\]', code)),
        "has_dict": bool(re.search(r'\{.*:.*\}', code)),
        "has_print": bool(re.search(r'\bprint\s*\(', code)),
        "has_assignment": bool(re.search(r'\w+\s*=\s*', code)),
        "has_try_except": bool(re.search(r'\btry\s*:', code)),
        "has_self": bool(re.search(r'\bself\.\w+', code)),
        "has_init": bool(re.search(r'__init__', code)),
        "has_decorator": bool(re.search(r'@\w+', code)),
        "has_string_literal": bool(re.search(r'["\'].*["\']', code)),
        "has_comparison": bool(re.search(r'[<>=!]=|[<>]', code)),
        "has_arithmetic": bool(re.search(r'[\+\-\*\/]', code)),
        "ends_with_colon": code.rstrip().endswith(":"),
        "ends_with_open_paren": code.rstrip().endswith("("),
        "ends_with_comma": code.rstrip().endswith(","),
        "is_incomplete_line": not code.rstrip().endswith((":", ")", "]", "}", "\n")),
    }

    # Detect the function name if present
    func_match = re.search(r'def\s+(\w+)\s*\(', code)
    patterns["function_name"] = func_match.group(1) if func_match else None

    # Detect class name if present
    class_match = re.search(r'class\s+(\w+)', code)
    patterns["class_name"] = class_match.group(1) if class_match else None

    # Detect imported modules
    import_matches = re.findall(r'(?:import|from)\s+([\w.]+)', code)
    patterns["imported_modules"] = import_matches

    # Count indentation level of last line
    last_line = code.rstrip().split("\n")[-1]
    patterns["last_indent"] = len(last_line) - len(last_line.lstrip())

    return patterns


def _detect_suggestion_patterns(suggestion: str) -> dict:
    """Analyze what the AI suggestion contains."""
    patterns = {
        "adds_return": bool(re.search(r'\breturn\b', suggestion)),
        "adds_function": bool(re.search(r'\bdef\s+\w+', suggestion)),
        "adds_loop": bool(re.search(r'\b(for|while)\s+', suggestion)),
        "adds_conditional": bool(re.search(r'\bif\s+', suggestion)),
        "adds_else": bool(re.search(r'\bel(se|if)\b', suggestion)),
        "adds_print": bool(re.search(r'\bprint\s*\(', suggestion)),
        "adds_variable": bool(re.search(r'\w+\s*=\s*', suggestion)),
        "adds_method_call": bool(re.search(r'\.\w+\s*\(', suggestion)),
        "adds_class": bool(re.search(r'\bclass\s+\w+', suggestion)),
        "adds_try_except": bool(re.search(r'\btry\s*:', suggestion)),
        "adds_recursion": False,
        "adds_list_operation": bool(re.search(r'\.(append|extend|insert|pop|remove)\s*\(', suggestion)),
        "adds_string_operation": bool(re.search(r'\.(join|split|strip|replace|format|upper|lower)\s*\(', suggestion)),
        "adds_dict_operation": bool(re.search(r'\.(keys|values|items|get|update)\s*\(', suggestion)),
        "adds_comparison": bool(re.search(r'[<>=!]=|[<>]', suggestion)),
        "adds_arithmetic": bool(re.search(r'[\+\-\*\/]', suggestion)),
        "adds_comment": bool(re.search(r'#\s*.+', suggestion)),
        "adds_docstring": bool(re.search(r'("""|\'\'\')', suggestion)),
        "adds_exception": bool(re.search(r'\braise\s+\w+', suggestion)),
        "adds_init": bool(re.search(r'__init__', suggestion)),
        "adds_self": bool(re.search(r'\bself\.\w+', suggestion)),
    }

    return patterns


def explain_suggestion(input_code: str, suggestion: str) -> list[dict]:
    """
    Analyze the input code and suggestion to generate human-readable
    explanations of WHY the model suggested that code.

    Returns a list of explanation items, each with:
      - icon: emoji icon
      - title: short title
      - detail: longer explanation
    """
    inp = _detect_input_patterns(input_code)
    sug = _detect_suggestion_patterns(suggestion)
    explanations = []

    # Check for recursion (function calls itself)
    if inp["function_name"] and inp["function_name"] in suggestion:
        sug["adds_recursion"] = True

    # ── Contextual explanations based on input → suggestion ──

    # 1. Function body completion
    if inp["has_function_def"] and inp["ends_with_colon"]:
        explanations.append({
            "icon": "🔧",
            "title": "Completing Function Body",
            "detail": f"Your function <code>{inp['function_name'] or ''}</code> "
                      f"ends with <code>:</code>, so the model predicted the next "
                      f"logical lines of the function body."
        })

    # 2. Recursive pattern detected
    if sug["adds_recursion"]:
        explanations.append({
            "icon": "🔁",
            "title": "Recursive Pattern Detected",
            "detail": f"The model detected that <code>{inp['function_name']}</code> "
                      f"likely uses recursion and added a self-referencing call, "
                      f"which is a common pattern for functions with base-case checks."
        })

    # 3. Return statement added
    if sug["adds_return"] and not inp["has_return"]:
        explanations.append({
            "icon": "📤",
            "title": "Added Return Statement",
            "detail": "The model added a <code>return</code> statement because "
                      "functions typically need to return a value. It predicted "
                      "the most likely return expression based on the function logic."
        })

    # 4. Conditional logic added
    if sug["adds_conditional"] or sug["adds_else"]:
        if inp["has_if_statement"]:
            explanations.append({
                "icon": "🔀",
                "title": "Extended Conditional Logic",
                "detail": "Your code has an <code>if</code> statement, so the model "
                          "predicted the corresponding <code>else/elif</code> branch "
                          "to handle the alternative case."
            })
        else:
            explanations.append({
                "icon": "🔀",
                "title": "Added Conditional Check",
                "detail": "The model added conditional logic to handle different "
                          "scenarios, which is a common next step after variable "
                          "assignments or data processing."
            })

    # 5. Loop body completion
    if inp["has_for_loop"] and inp["ends_with_colon"]:
        explanations.append({
            "icon": "🔄",
            "title": "Completing Loop Body",
            "detail": "Your <code>for</code> loop ends with <code>:</code>, so the "
                      "model predicted what operations to perform on each iteration."
        })

    if inp["has_while_loop"] and inp["ends_with_colon"]:
        explanations.append({
            "icon": "🔄",
            "title": "Completing While Loop",
            "detail": "Your <code>while</code> loop needs a body. The model "
                      "predicted the loop operations and likely termination logic."
        })

    # 6. Class method suggestion
    if inp["has_class_def"] or inp["has_init"]:
        if sug["adds_function"]:
            explanations.append({
                "icon": "🏗️",
                "title": "Added Class Method",
                "detail": f"Since you defined class <code>{inp['class_name'] or ''}</code>, "
                          f"the model predicted the next method that this class likely needs."
            })
        if sug["adds_self"]:
            explanations.append({
                "icon": "📦",
                "title": "Used Instance Attributes",
                "detail": "The model used <code>self.</code> attributes because "
                          "your class context suggests instance-level state management."
            })

    # 7. Import-based suggestions
    if inp["has_import"] and inp["imported_modules"]:
        modules = ", ".join(f"<code>{m}</code>" for m in inp["imported_modules"][:3])
        explanations.append({
            "icon": "📚",
            "title": "Following Import Context",
            "detail": f"You imported {modules}, so the model predicted the most "
                      f"common operations and function calls associated with "
                      f"{'these libraries' if len(inp['imported_modules']) > 1 else 'this library'}."
        })

    # 8. List/data operations
    if inp["has_list"] and sug["adds_list_operation"]:
        explanations.append({
            "icon": "📋",
            "title": "List Operation Suggested",
            "detail": "The model detected a list in your code and suggested "
                      "common list operations like append, extend, or iteration."
        })

    # 9. Error handling
    if sug["adds_try_except"]:
        explanations.append({
            "icon": "🛡️",
            "title": "Added Error Handling",
            "detail": "The model suggested <code>try/except</code> blocks to handle "
                      "potential errors, which is a best practice for robust code."
        })

    # 10. Print/output added
    if sug["adds_print"] and not inp["has_print"]:
        explanations.append({
            "icon": "🖨️",
            "title": "Added Output Statement",
            "detail": "The model added a <code>print()</code> call to display "
                      "results, which is a common next step after data processing."
        })

    # 11. Method chain / API usage
    if sug["adds_method_call"]:
        explanations.append({
            "icon": "⛓️",
            "title": "Method Call Predicted",
            "detail": "The model predicted method calls based on the object types "
                      "and libraries in your code. It follows common API usage patterns."
        })

    # 12. Completing an incomplete line
    if inp["is_incomplete_line"] and not inp["ends_with_colon"]:
        explanations.append({
            "icon": "✏️",
            "title": "Completed Partial Code",
            "detail": "Your last line appeared incomplete, so the model finished "
                      "it first before generating additional lines."
        })

    # 13. Arithmetic/computation
    if sug["adds_arithmetic"] and not inp["has_arithmetic"]:
        explanations.append({
            "icon": "🧮",
            "title": "Added Computation",
            "detail": "The model added arithmetic operations to compute values, "
                      "which follows logically from the variables in your code."
        })

    # 14. Docstring added
    if sug["adds_docstring"]:
        explanations.append({
            "icon": "📝",
            "title": "Added Documentation",
            "detail": "The model suggested a docstring to document the function or "
                      "class, following Python best practices for code readability."
        })

    # ── Fallback: generic but still helpful ──
    if not explanations:
        explanations.append({
            "icon": "🤖",
            "title": "Pattern-Based Prediction",
            "detail": "The model analyzed the structure, keywords, and patterns in "
                      "your code and predicted the most statistically likely continuation "
                      "based on millions of code examples it was trained on."
        })

    # Always add this as the last explanation
    explanations.append({
        "icon": "🧠",
        "title": "How It Works",
        "detail": "DistilGPT2 reads your code as a sequence of tokens and predicts "
                  "the most probable next tokens. It uses patterns learned from "
                  "large-scale text data to generate contextually relevant code."
    })

    return explanations


EXAMPLE_SNIPPETS = {
    "Python - Function": "def fibonacci(n):\n    if n <= 1:\n        return n",
    "Python - Class": "class Calculator:\n    def __init__(self):\n        self.result = 0",
    "Python - Loop": "numbers = [1, 2, 3, 4, 5]\nfor num in numbers:",
    "Python - Import": "import pandas as pd\ndf = pd.read_csv('data.csv')",
    "JavaScript - Function": "function greet(name) {\n    return",
    "HTML - Basic": "<!DOCTYPE html>\n<html>\n<head>\n    <title>",
}
