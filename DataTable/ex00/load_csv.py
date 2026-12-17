import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Loads CSV dataset, prints its dimensions, and returns it.
    Returns None if an error occurs."""
    try:
        if not isinstance(path, str) or path.strip() == "":
            raise ValueError("Invalid file path")
        if not path.endswith(".csv"):
            raise TypeError("Invalid file type")
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except (
        OSError,
        ValueError,
        TypeError
    ) as e:
        print(e)
        return None


def main():
    """Test the load function."""
    print(load("life_expectancy_years.csv"))


if __name__ == "__main__":
    main()
