"""Command-line interface for calculator operations."""

import argparse

import calculator


OPERAND_COUNTS = {
    "add": 2,
    "subtract": 2,
    "multiply": 2,
    "divide": 2,
    "power": 2,
    "sqrt": 1,
    "modulo": 2,
}


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="python3 -m calculator_cli",
        description="Run a calculator operation on two numbers, or one for sqrt.",
    )
    parser.add_argument("operation", choices=OPERAND_COUNTS)
    # Keep negative scientific notation and other signed floats as operands.
    parser.add_argument("operands", nargs=argparse.REMAINDER, metavar="OPERAND")
    args = parser.parse_args(argv)

    expected = OPERAND_COUNTS[args.operation]
    if args.operands[:1] in (["-h"], ["--help"]):
        operation_parser = argparse.ArgumentParser(
            prog=f"{parser.prog} {args.operation}",
        )
        for index in range(1, expected + 1):
            operation_parser.add_argument(f"operand{index}", metavar=f"OPERAND{index}")
        operation_parser.print_help()
        operation_parser.exit()

    if len(args.operands) != expected:
        parser.error(f"{args.operation} requires {expected} operand(s)")

    try:
        operands = [float(value) for value in args.operands]
    except ValueError as error:
        parser.error(str(error))

    operation = getattr(calculator, args.operation, None)
    if operation is None:
        parser.exit(1, f"error: {args.operation} is unavailable\n")

    try:
        result = operation(*operands)
    except (ArithmeticError, ValueError) as error:
        parser.exit(1, f"error: {error}\n")

    print(result)


if __name__ == "__main__":
    main()
