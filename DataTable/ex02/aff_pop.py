from load_csv import load
import pandas as pf
import matplotlib.pyplot as plt


def convert_population(value: str) -> float:
    """Converts the population value into a number."""
    value = str(value).strip()
    if value.endswith("M"):
        return float(value[:-1]) * 1000000
    if value.endswith("k"):
        return float(value[:-1]) * 1000
    if value.endswith("B"):
        return float(value[:-1]) * 1000000000
    return float(value)


def main():
    """Compare the population of 2 countries."""
    df = load("population_total.csv")
    if df is None:
        return
    try:
        lebanon = df[df["country"] == "Lebanon"]
        colombia = df[df["country"] == "Colombia"]
        if lebanon.empty or colombia.empty:
            print("Country not found")
            return
        year_cols = [str(y) for y in range(1800, 2051)]
        years = list(range(1800, 2051))
        pop_lebanon = lebanon[year_cols].iloc[0]
        pop_colombia = colombia[year_cols].iloc[0]
        result_L = [convert_population(value) for value in pop_lebanon]
        result_C = [convert_population(value) for value in pop_colombia]
    except (KeyError, ValueError, IndexError, TypeError):
        print("Error bad dataset")
        return
    plt.plot(years, result_L, label="Lebanon")
    plt.plot(years, result_C, label="Colombia")
    plt.xticks(range(1800, 2041, 40))
    plt.yticks([20e6, 40e6, 60e6], ["20M", "40M", "60M"])
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.title("Population Projections")
    plt.legend(loc="lower right")
    plt.show()


if __name__ == "__main__":
    main()
