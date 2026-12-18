from typing import Any


def callLimit(limit: int):
    """Decorator factory: limit how many times a function can be called."""
    count = 0

    def callLimiter(function):
        """Decorator: wrap the function."""

        def limit_function(*args: Any, **kwds: Any):
            """Call the original function."""
            nonlocal count
            if count >= limit:
                print(f"Error: {function} call too many times")
                return
            count += 1
            return function(*args, **kwds)

        return limit_function

    return callLimiter


def main() -> None:
    """Run module entry point."""
    return None


if __name__ == "__main__":
    main()
