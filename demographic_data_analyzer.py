import pandas as pd
import numpy as np

def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv", 
                 sep=",",
                 header=0)

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = df["race"].value_counts()

    # What is the average age of men?
    age_of_men = df[df['sex'] == 'Male']
    average_age_men = np.round(np.average(age_of_men['age']), 1)

    # What is the percentage of people who have a Bachelor's degree?
    education = df['education'].value_counts()
    # Value counts sums the number of people at each education level, selects no. bachelors, divided by total number of people then times by 100 for percentage.
    percentage_bachelors = np.round((education['Bachelors']/education.sum()) * 100, 1)

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    higher_education = np.round((education.loc[['Bachelors', 'Masters', 'Doctorate']].sum()/education.sum()) * 100,1)
    lower_education = np.round((education.drop(['Bachelors', 'Masters', 'Doctorate']).sum()/education.sum()) * 100, 1)
    education_salarys = df[['education']]
    # percentage with salary >50K
    education_salarys = df[['education', 'salary']]

    # Filters df to include people completed higher education and people that didn't complete higher education:
    in_higher_educaiton = education_salarys[education_salarys['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    in_lower_education = education_salarys[~education_salarys['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]

    # From higher education and then lower education groups  filters for those with salarys >50K.
    only_rich_he = in_higher_educaiton.loc[in_higher_educaiton['salary'] == '>50K']
    only_rich_le = in_lower_education.loc[in_lower_education['salary'] == '>50K']
    # Calculates the percentage 
    higher_education_rich = np.round((len(only_rich_he)/len(in_higher_educaiton)) * 100, 1)
    lower_education_rich = np.round((len(only_rich_le)/ len(in_lower_education)) * 100, 1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    # Returns dataframe only containing those of work the min num hours per week.
    num_min = df[df['hours-per-week'] == min_work_hours]
    # Returns df containing those who work min num hours per week AND have a salary of over 50k.
    rich_min = df[(df['hours-per-week'] == min_work_hours) & (df['salary'] == '>50K')]

    rich_percentage = (len(rich_min)/len(num_min))*100

    # What country has the highest percentage of people that earn >50K?
    # Restirct database to salary and native-country for computational efficiency.
    # Restirct database to salary and native-country for computational efficiency.
    df_sc = df[['salary','native-country']]

    # Creates "num-high-earners" column representing the number of people earning over 50K per country.
    num_rich_country = df_sc[df_sc['salary'] == '>50K']['native-country'].value_counts().reset_index(name ="num-high-earners")

    # Returns the number of workers for each country 
    num_workers_country = df_sc['native-country'].value_counts().reset_index(name ="total-earners")
    # Like SQL merge makes sure its on 'native-country'
    num_rich_country = num_rich_country.merge(
        num_workers_country[['native-country', 'total-earners']],
        on='native-country',
        how='left'
         )
    # # Creates a percentage of high earners column onto the num of workers
    num_rich_country['perc-high-earners'] = (num_rich_country['num-high-earners']/num_rich_country['total-earners']) * 100
    # print(num_rich_country)
    richest_country_percentage = num_rich_country[num_rich_country["perc-high-earners"] == num_rich_country["perc-high-earners"].max()]

    highest_earning_country = richest_country_percentage['native-country'].iloc[0]
    highest_earning_country_percentage = np.round(richest_country_percentage['perc-high-earners'].iloc[0],1)

    # Identify the most popular occupation for those who earn >50K in India.
    ## Filter by country is india, those earning over >50k and then sum the number of people for each occupation.
    # Create dataframe only containing the country, occupation and salary.
    occupation_salary_country = df[['native-country', 'salary', 'occupation']]
    # Filtering by country = india and earning over 50k
    filtered = occupation_salary_country[(occupation_salary_country['native-country'] == 'India') & (occupation_salary_country['salary'] == '>50K')]
    # Creates a new column with Num-Per-Occupation represeting the number of workers in each occupation earning over 50k.
    occupation_numbers_high_earners = filtered['occupation'].value_counts().reset_index(name = "Num-per-occupation")
    # Returns the occupation with the higher number of workers as a df.
    occupation_max_workers = occupation_numbers_high_earners[occupation_numbers_high_earners["Num-per-occupation"] == occupation_numbers_high_earners["Num-per-occupation"].max()]
    top_IN_occupation = occupation_max_workers['occupation'].iloc[0]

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
