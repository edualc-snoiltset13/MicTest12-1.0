def fibonacci(n):
    """Return a list with the first n numbers of the Fibonacci series."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    series = []
    a, b = 0, 1
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series


def fibonacci_at(n):
    """Return the nth Fibonacci number (0-indexed)."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main():
    print("Fibonacci Series")
    try:
        n = int(input("How many terms? "))
        print(", ".join(str(num) for num in fibonacci(n)))
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
