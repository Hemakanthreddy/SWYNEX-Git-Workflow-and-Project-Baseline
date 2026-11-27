"""Core calculator operations."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a: float, op: str, b: float) -> float:
    """Apply the operator `op` to a and b."""
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator: {op!r}. Use one of {list(OPERATIONS)}")
    return OPERATIONS[op](a, b)
