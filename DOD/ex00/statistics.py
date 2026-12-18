from typing import Any


def quartile(data: list, q: float) -> float:
    """Return the value at fraction q of a sorted list."""
    index = int(len(data) * q)
    return float(data[index])


def variance(data: tuple) -> float:
    """Return the variance: the mean of the squared distances to the mean."""
    mean = sum(data) / len(data)
    return sum((x - mean) ** 2 for x in data) / len(data)


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print the statistics asked for in kwargs for the numbers in args."""
    valid_stats = ("mean", "median", "quartile", "std", "var")
    valid_numbers = (
        len(args) > 0
        and all(
            isinstance(x, (int, float)) and not isinstance(x, bool)
            for x in args
        )
    )
    data = sorted(args) if valid_numbers else []
    for stat in kwargs.values():
        if stat not in valid_stats:
            continue
        if not valid_numbers:
            print("ERROR")
            continue
        if stat == "mean":
            print(f"mean : {sum(args) / len(args)}")
        elif stat == "median":
            n = len(data)
            if n % 2 == 1:
                median = data[n // 2]
            else:
                median = (data[n // 2 - 1] + data[n // 2]) / 2
            print(f"median : {median}")
        elif stat == "quartile":
            print(f"quartile : {[quartile(data, 0.25), quartile(data, 0.75)]}")
        elif stat == "std":
            print(f"std : {variance(args) ** 0.5}")
        elif stat == "var":
            print(f"var : {variance(args)}")


def main() -> None:
    """Run module entry point."""
    return None


if __name__ == "__main__":
    main()
