"""Command-line entry point for the SWYNEX Calculator.

Usage:
    python -m app.main 12 + 30      # one-shot mode
    python -m app.main              # interactive mode
"""
import sys

from app import __version__
from app.calculator import OPERATIONS, calculate


def parse_and_run(tokens):
    if len(tokens) != 3:
        raise ValueError("Enter an expression like: 12 + 30")
    a, op, b = tokens
    return calculate(float(a), op, float(b))


def interactive():
    print(f"SWYNEX Calculator v{__version__}")
    print(f"Operators: {' '.join(OPERATIONS)}  |  type 'q' to quit")
    while True:
        line = input(">>> ").strip()
        if line.lower() in {"q", "quit", "exit"}:
            print("Bye!")
            break
        try:
            print(parse_and_run(line.split()))
        except ValueError as err:
            print(f"Error: {err}")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv:
        try:
            print(parse_and_run(argv))
        except ValueError as err:
            print(f"Error: {err}")
            return 1
        return 0
    interactive()
    return 0


if __name__ == "__main__":
    sys.exit(main())
