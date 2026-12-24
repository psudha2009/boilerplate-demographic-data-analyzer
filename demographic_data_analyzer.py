import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # How many of each race are represented in this dataset?
    race_count = df["race"].value_counts()

    # What is the average age of men?
    average_age_men = round(
        df[df["sex"] == "Male"]["age"].mean(), 1
    )

    # What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )

    # With and without Bachelors, Masters, or Doctorate
    higher_education = df[
        df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    ]

    lower_education = df[
        ~df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    ]

    # Percentage with salary >50K
    higher_education_rich = round(
        (higher_education["salary"] == ">50K").mean() * 100, 1
    )

    lower_education_rich = round(
        (lower_education["salary"] == ">50K").mean() * 100, 1
    )

    # Minimum number of hours worked per week
    min_work_hours = df["hours-per-week"].min()

    # Number of people working minimum hours
    num_min_workers = df[
        df["hours-per-week"] == min_work_hours
    ].shape[0]

    # Percentage of minimum-hour workers earning >50K
    rich_percentage = round(
        (
            df[
                (df["hours-per-week"] == min_work_hours)
                & (df["salary"] == ">50K")
            ].shape[0]
            / num_min_workers
        ) * 100,
        1
    )

    # Country with highest percentage earning >50K
    country_percentages = df.groupby("native-country")["salary"].apply(
        lambda x: (x == ">50K").mean() * 100
    )

    highest_earning_country = country_percentages.idxmax()

    highest_earning_country_percentage = round(
        country_percentages.max(), 1
    )

    # Most popular occupation for people earning >50K in India
    top_IN_occupation = df[
        (df["native-country"] == "India")
        & (df["salary"] == ">50K")
    ]["occupation"].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }