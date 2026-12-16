def slice_me(family: list, start: int, end: int) -> list:
    """Print the 2D list shape and return the slice from start to end."""
    if not isinstance(family, list):
        print("Error: family must be a list")
        return []
    if not family:
        print("Error: family list is empty")
        return []
    if (isinstance(start, bool) or not isinstance(start, int)
            or isinstance(end, bool) or not isinstance(end, int)):
        print("Error: start and end must be integers")
        return []
    if not all(isinstance(row, list) for row in family):
        print("Error: family must be a 2D list")
        return []
    rows = len(family)
    columns = len(family[0])
    for row in family:
        if len(row) != columns:
            print("Error: rows do not have the same size")
            return []
    print(f"My shape is : ({rows}, {columns})")
    new_family = family[start:end]
    new_cols = len(new_family[0]) if new_family else 0
    print(f"My new shape is : ({len(new_family)}, {new_cols})")
    return new_family


def main():
    """Run sample tests for slice_me."""
    try:
        family = [[1.80, 78.4],
                  [2.15, 102.7],
                  [2.10, 98.5],
                  [1.88, 75.2]]
        print(slice_me(family, 0, 2))
        print(slice_me(family, 1, -2))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
