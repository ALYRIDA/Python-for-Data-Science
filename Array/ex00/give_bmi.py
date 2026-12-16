import math


def _check_numbers(values: list, name: str) -> None:
    """Validate that values is a list of finite int or float items."""
    if not isinstance(values, list):
        raise TypeError(f"{name} must be a list")
    for item in values:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise TypeError(f"{name} must contain only int or float")
        if not math.isfinite(item):
            raise ValueError(f"{name} must contain only finite numbers")


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Calculate BMI values from lists of heights and weights."""
    _check_numbers(height, "height")
    _check_numbers(weight, "weight")
    if len(height) != len(weight):
        raise ValueError("height and weight must have the same size")
    for h in height:
        if h <= 0:
            raise ValueError("height must be greater than 0")
    for w in weight:
        if w <= 0:
            raise ValueError("weight must be greater than 0")
    result = []
    for h, w in zip(height, weight):
        result.append(w / h ** 2)
    return result


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return booleans indicating whether each BMI exceeds limit."""
    _check_numbers(bmi, "bmi")
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be an int")
    return [value > limit for value in bmi]


def main():
    """Run sample tests for give_bmi and apply_limit."""
    try:
        height = [2.71, 1.15]
        weight = [165.3, 38.4]
        bmi = give_bmi(height, weight)
        print(bmi, type(bmi))
        print(apply_limit(bmi, 26))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
