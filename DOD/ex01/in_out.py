def square(x: int | float) -> int | float:
    """Return the square of x."""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x raised to the power of itself."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a function that applies `function` again on each call."""
    count = x

    def inner() -> float:
        """Apply the function to the previous result and return it."""
        nonlocal count
        count = function(count)
        return count

    return inner


def main() -> None:
    """Run module entry point."""
    return None


if __name__ == "__main__":
    main()
