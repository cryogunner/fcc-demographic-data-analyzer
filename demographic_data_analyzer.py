import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('adult.data.csv')

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = df['race'].value_counts()

    # What is the average age of men?
    men_df=df[df['sex']=='Male']
    age=men_df['age']
    average_age_men = round(age.mean(),1)

    # What is the percentage of people who have a Bachelor's degree?
    bachelor=df['education']=='Bachelors'
    percentage_bachelors = round((bachelor.sum()/len(df))*100,1)

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    advanced_ed=['Bachelors','Masters','Doctorate']
    higher_education = df['education'].isin(advanced_ed)
    hed_rich=df[higher_education&(df['salary']=='>50K')]
    lower_education = ~df['education'].isin(advanced_ed)
    led_rich=df[lower_education&(df['salary']=='>50K')]

    # percentage with salary >50K
    higher_education_rich = round((len(hed_rich)/higher_education.sum())*100,1)
    lower_education_rich = round((len(led_rich)/lower_education.sum())*100,1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    rich_min_workers=df[(df['hours-per-week']==min_work_hours) &(df['salary']=='>50K')]
    num_min_workers = (df['hours-per-week']==min_work_hours).sum()
    rich_percentage = (len(rich_min_workers)/num_min_workers)*100

    # What country has the highest percentage of people that earn >50K?
    rich=df[df['salary']=='>50K']
    rich_count=rich['native-country'].value_counts()
    total_count=df['native-country'].value_counts()
    high_perc=round((rich_count/total_count)*100,1)
    highest_earning_country = high_perc.idxmax()
    highest_earning_country_percentage =high_perc.max()

    # Identify the most popular occupation for those who earn >50K in India.
    india=df[(df['native-country']=='India')&(df['salary']=='>50K')]
    india_count=india['occupation'].value_counts()
    top_IN_occupation = india_count.idxmax()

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
