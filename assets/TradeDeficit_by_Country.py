

import matplotlib.pyplot as plt
import pandas as pd


def FirstPlot(name):
    fig = plt.figure()
    Data = pd.read_csv(name, index_col=0)
    sorted_data = Data.sort_values(by="exports", ascending=False)
    top10 = sorted_data.iloc[0:10]
    trade_sd = top10.exports - top10.imports
    listofsd = list(trade_sd)
    countries = list(top10.index)
    plt.bar(countries, listofsd, color=["g", "r", "g", "g", "r", "r", "g", "g", "g", "g"])
    plt.xticks(rotation=90)
    plt.xlabel("Countries")
    plt.ylabel("Trade Surplus/Deficit")
    plt.title("Trade Surplus/Deficit of the 10 Countries with the most export value")
    return fig


def SecondPlot(name):
    fig = plt.figure()
    Data = pd.read_csv(name, index_col=0)
    sorted_data = Data.sort_values(by="gdp_per_capita", ascending=False)
    x = ['country_comparison_education_expenditures', 'inflation_rate', 'industrial_production_growth_rate', 'taxes_and_other_revenues', 'public_debt']

# The individual countries, hard coded instead of for loops
    bottom1 = [sorted_data.country_comparison_education_expenditures.iloc[len(sorted_data) - 1],
               sorted_data.inflation_rate.iloc[len(sorted_data) - 1],
               sorted_data.industrial_production_growth_rate.iloc[len(sorted_data) - 1],
               sorted_data.taxes_and_other_revenues.iloc[len(sorted_data) - 1],
               sorted_data.public_debt.iloc[len(sorted_data) - 1]]
    bottom2 = [sorted_data.country_comparison_education_expenditures.iloc[len(sorted_data) - 2],
               sorted_data.inflation_rate.iloc[len(sorted_data) - 2],
               sorted_data.industrial_production_growth_rate.iloc[len(sorted_data) - 2],
               sorted_data.taxes_and_other_revenues.iloc[len(sorted_data) - 2],
               sorted_data.public_debt.iloc[len(sorted_data) - 2]]
    bottom3 = [sorted_data.country_comparison_education_expenditures.iloc[len(sorted_data) - 3],
               sorted_data.inflation_rate.iloc[len(sorted_data) - 3],
               sorted_data.industrial_production_growth_rate.iloc[len(sorted_data) - 3],
               sorted_data.taxes_and_other_revenues.iloc[len(sorted_data) - 3],
               sorted_data.public_debt.iloc[len(sorted_data) - 3]]
    bottom4 = [sorted_data.country_comparison_education_expenditures.iloc[len(sorted_data) - 4],
               sorted_data.inflation_rate.iloc[len(sorted_data) - 4],
               sorted_data.industrial_production_growth_rate.iloc[len(sorted_data) - 4],
               sorted_data.taxes_and_other_revenues.iloc[len(sorted_data) - 4],
               sorted_data.public_debt.iloc[len(sorted_data) - 4]]
    bottom5 = [sorted_data.country_comparison_education_expenditures.iloc[len(sorted_data) - 5],
               sorted_data.inflation_rate.iloc[len(sorted_data) - 5],
               sorted_data.industrial_production_growth_rate.iloc[len(sorted_data) - 5],
               sorted_data.taxes_and_other_revenues.iloc[len(sorted_data) - 5],
               sorted_data.public_debt.iloc[len(sorted_data) - 5]]
    top1 = [sorted_data.country_comparison_education_expenditures.iloc[0],
            sorted_data.inflation_rate.iloc[0],
            sorted_data.industrial_production_growth_rate.iloc[0],
            sorted_data.taxes_and_other_revenues.iloc[0],
            sorted_data.public_debt.iloc[0]]
    top2 = [sorted_data.country_comparison_education_expenditures.iloc[1],
            sorted_data.inflation_rate.iloc[1],
            sorted_data.industrial_production_growth_rate.iloc[1],
            sorted_data.taxes_and_other_revenues.iloc[1],
            sorted_data.public_debt.iloc[1]]

    top3 = [sorted_data.country_comparison_education_expenditures.iloc[2],
            sorted_data.inflation_rate.iloc[2],
            sorted_data.industrial_production_growth_rate.iloc[2],
            sorted_data.taxes_and_other_revenues.iloc[2],
            sorted_data.public_debt.iloc[2]]

    top4 = [sorted_data.country_comparison_education_expenditures.iloc[3],
            sorted_data.inflation_rate.iloc[3],
            sorted_data.industrial_production_growth_rate.iloc[3],
            sorted_data.taxes_and_other_revenues.iloc[3],
            sorted_data.public_debt.iloc[3]]

    top5 = [sorted_data.country_comparison_education_expenditures.iloc[4],
            sorted_data.inflation_rate.iloc[4],
            sorted_data.industrial_production_growth_rate.iloc[4],
            sorted_data.taxes_and_other_revenues.iloc[4],
            sorted_data.public_debt.iloc[4]]
    plt.plot(x, bottom5)
    plt.plot(x, bottom4)
    plt.plot(x, bottom3)
    plt.plot(x, bottom2)
    plt.plot(x, bottom1)
    plt.plot(x, top1)
    plt.plot(x, top2)
    plt.plot(x, top3)
    plt.plot(x, top4)
    plt.plot(x, top5)
    plt.legend(["South Georgia\nand South\nSandwich Islands", "Spratly Islands", "Svalbard",
                "United States\nPacific Island\nWildlife Refuges", "Wake Island", "Liechtenstein", "Macau", "Monaco",
                "Luxembourg", "Bermuda"], loc="center left", bbox_to_anchor=(1, 0.5), prop={"size": 6})
    return fig

def ThirdPlot(name):
    fig = plt.figure()
    Data = pd.read_csv(name, index_col=0)
    sorted_data = Data.sort_values(by="gdp_per_capita", ascending=False)
    sorted_data = sorted_data.dropna(subset='country_comparison_railways')
    sorted_data = sorted_data.dropna(subset='country_comparison_roadways')
    sorted_data = sorted_data.dropna(subset='gdp_per_capita')
    # I have to exclude US because the scale is too high (there is sooo many roadways) that you cannot see any difference in the railway (also barely any in roadway) data for the other countries
    sorted_data = sorted_data.drop("United-States")
    # get the top 50 countries
    top50 = sorted_data.iloc[0:50]
    countries = top50.index
    railway = top50.country_comparison_railways
    roadway = top50.country_comparison_roadways
    plt.scatter(countries, railway, color="g", marker="*")
    plt.scatter(countries, roadway, color="r", marker=".")
    plt.xticks(rotation=90)
    plt.title("Comparison of the amount of railways to roadways for the richest 50 countries outside the US")
    plt.xlabel("Countries")
    plt.ylabel("Amount of railways or roadways")
    # I wanted to see the difference in the amount of roadways and railways for rich countries, I think it is interesting because of environmental concerns.
    # The graphs kind of made it clear to me how little railways you need for the same travel as roadways
    # Even countries with established and good train systems, ones where you can basically get anywhere in the country, had so much more roadways.
    return fig
FirstPlot("data.csv")
plt.show()