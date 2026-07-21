def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator: {op}")
    return OPERATIONS[op](a, b)


def sum_evens(numbers):
    total = 0
    for i, n in enumerate(numbers):
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError(
                f"Expected an integer at index {i}, got {type(n).__name__}: {n!r}"
            )
        if n % 2 == 0:
            total += n
    return total


def main():
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    try:
        a = float(input("First number: "))
        op = input("Operator: ").strip()
        b = float(input("Second number: "))
        print(f"Result: {calculate(a, op, b)}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
