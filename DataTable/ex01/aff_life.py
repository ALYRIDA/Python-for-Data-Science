from load_csv import load
import matplotlib.pyplot as plt


def main():
    """Display life expectancy projections for Lebanon."""
    df = load("life_expectancy_years.csv")
    if df is None:
        return
    try:
        lebanon = df[df["country"] == "Lebanon"]
        if lebanon.empty:
            print("Country not found")
            return
        if lebanon.shape[1] < 2:
            raise ValueError("Missing year columns")
        years = lebanon.columns[1:].astype(int)
        life = lebanon.iloc[0, 1:].astype(float)
    except (KeyError, ValueError, IndexError, TypeError):
        print("Error bad dataset")
        return
    plt.title("Lebanon Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.plot(years, life)
    plt.xticks(years[::40])
    plt.show()


if __name__ == "__main__":
    main()
