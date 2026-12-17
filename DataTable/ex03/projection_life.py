from load_csv import load
import pandas as pd
import matplotlib.pyplot as plt


def main():
    """Display income and life expectancy in 1900."""
    try:
        life = load("life_expectancy_years.csv")
        income = load(
            "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
        )
        if life is None or income is None:
            return
        try:
            life_1900 = life[["country", "1900"]]
            income_1900 = income[["country", "1900"]]
            life_1900 = life_1900.rename(columns={"1900": "life"})
            income_1900 = income_1900.rename(columns={"1900": "income"})
            merged = pd.merge(life_1900, income_1900, on="country")
            x = merged["income"].astype(float)
            y = merged["life"].astype(float)
        except (KeyError, ValueError, TypeError):
            print("Error bad dataset")
            return
        plt.scatter(x, y)
        plt.title("1900")
        plt.xscale('log')
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.yticks(range(20, 56, 5))
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.show()
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
