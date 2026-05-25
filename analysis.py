import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    df = pd.read_csv('netflix_titles.csv')
    return df

def basic_info(df):
    print("Basic Information:")
    df.info()

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

def clean_data(df):
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Not Available')
    df['country'] = df['country'].fillna('Unknown')
    df['rating'] = df['rating'].fillna('Not Rated')
    df['duration'] = df['duration'].fillna('Unknown')
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['date_added'] = df['date_added'].fillna(pd.Timestamp('2000-01-01'))
    return df

def type_analysis(df):
    print("\nMovies vs TV Shows:")
    print(df['type'].value_counts())
    plt.figure(figsize=(5,4))
    sns.countplot(data=df, x='type')
    plt.title("Movies vs TV Shows")
    plt.show()

    print("\nINSIGHT:")
    print("Netflix has more Movies compared to TV Shows, showing movie dominance on the platform.")

def country_analysis(df):
    print("\nTop 10 Countries:")
    print(df['country'].value_counts().head(10))

    plt.figure(figsize=(10,5))
    df['country'].value_counts().head(10).plot(kind='bar')
    plt.title("Top Countries on Netflix")
    plt.xticks(rotation=45)
    plt.show()        

    print("\nINSIGHT:")
    print("The majority of content on Netflix comes from the United States, followed by India and the United Kingdom.")

def rating_analysis(df):
    print("\nRating Distribution:")
    print(df['rating'].value_counts())

    plt.figure(figsize=(8,4))
    sns.countplot(data=df, y='rating', order=df['rating'].value_counts().index)
    plt.title("Ratings Distribution")
    plt.show()

    print("\nINSIGHT:")
    print("Most content on Netflix is rated TV-MA and TV-14, targeting mature audiences.")

def year_analysis(df):
    df['year_added'] = df['date_added'].dt.year

    plt.figure(figsize=(10,5))
    df['year_added'].value_counts().sort_index().plot(kind='line', marker='o')
    plt.title("Content Added Over Years")
    plt.xlabel("Year")
    plt.ylabel("Count")
    plt.show()

    print("\nINSIGHT:")
    print("Content addition peaked between 2018 and 2020, showing Netflix's rapid expansion period.")

def genre_analysis(df):
    print("\nTop Genres:")

    genres = df['listed_in'].str.split(', ')
    all_genres = genres.explode()

    print(all_genres.value_counts().head(10))

    plt.figure(figsize=(10,5))
    all_genres.value_counts().head(10).plot(kind='bar')
    plt.title("Top Genres")
    plt.xticks(rotation=45)
    plt.show()          

    print("\nINSIGHT:")
    print("Drama and Comedy are the most common genres, indicating global audience preference.")


def main():
    df = load_data()
    print(df.head())
    basic_info(df)
    df = clean_data(df)
    print("\nData Cleaned Successfully")
    print("\nMissing Values After Cleaning:")
    print(df.isnull().sum())
    type_analysis(df)
    country_analysis(df)
    rating_analysis(df)
    year_analysis(df)
    genre_analysis(df)


if __name__ == "__main__":
    main()