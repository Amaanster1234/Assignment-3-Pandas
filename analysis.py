import pandas as pd
import numpy as np

#--------------------------------
#Load and combine datasets
#--------------------------------

def load_and_combine(sepal_path, petal_path):
    sepal_df = pd.read_csv(sepal_path)
    petal_df = pd.read_csv(petal_path)

    sepal_df.columns = sepal_df.columns.str.strip()
    petal_df.columns = petal_df.columns.str.strip()

    sepal_df = sepal_df.drop(columns=["Unnamed: 0"], errors="ignore")
    petal_df = petal_df.drop(columns=["Unnamed: 0"], errors="ignore")

    merged_df = pd.merge(sepal_df, petal_df, how="inner", on=["sample_id", "species"])

    print("Merged columns:", merged_df.columns.tolist())
    print("Merged shape:", merged_df.shape)

    needed = ["sample_id", "species", "petal_length", "petal_width", "sepal_length", "sepal_width"]

    merged_df = merged_df[needed]
    return merged_df

#--------------------------------
#Correlation Comparisons
#--------------------------------

def calculate_correleations(df):
    numeric_cols = ["petal_length", "petal_width", "sepal_length", "sepal_width"]

    corr_matrix = df[numeric_cols].corr()

    pairs = []
    for i in range(len(numeric_cols)):
        for j in range(i + 1, len(numeric_cols)):
            var1 = numeric_cols[i]
            var2 = numeric_cols[j]
            value = corr_matrix.loc[var1, var2]
            pairs.append((var1, var2, value))
    
    results = pd.DataFrame(pairs, columns=["variable_1", "variable_2", "correlation"])

    return results.sort_values(by="correlation", ascending=False)

#--------------------------------
#Summary statistics
#--------------------------------

def calculate_means(df):
    numeric_cols = ["petal_length", "petal_width", "sepal_length", "sepal_width"]
    return df.groupby("species")[numeric_cols].mean()

def calculate_medians(df):
    numeric_cols = ["petal_length", "petal_width", "sepal_length", "sepal_width"]
    return df.groupby("species")[numeric_cols].median()

def calculate_std(df):
    numeric_cols = ["petal_length", "petal_width", "sepal_length", "sepal_width"]
    return df.groupby("species")[numeric_cols].std()

#---------------------------------
#Species similarity
#---------------------------------

def calculate_similarity(df):
    means = calculate_means(df)
    species = list(means.index)

    results = []

    for i in range(len(species)):
        for j in range(i+1, len(species)):
            s1 = species[i]
            s2 = species[j]

            distance = np.linalg.norm(means.loc[s1] - means.loc[s2])

            results.append((s1, s2, distance))

    similarity_df = pd.DataFrame(results, columns=["species_1", "species_2", "distance_between_means"])

    return similarity_df.sort_values(by="distance_between_means")

#---------------------------------
#Main program
#---------------------------------

def main():
    
    sepal_path = "Sepal_Data.csv"
    petal_path = "Petal_Data.csv"

    print("\n1. Combining datasets\n")
    iris_df = load_and_combine(sepal_path, petal_path)
    print("Combined shape:", iris_df.shape)
    print(iris_df.head(), "\n")

    print("2. Correlations between variables\n")
    correlations = calculate_correleations(iris_df)
    print(correlations, "\n")

    print("3. Mean of each variable by species\n")
    means = calculate_means(iris_df)
    print(means, "\n")

    print("4. Median of each variable by species\n")
    medians = calculate_medians(iris_df)
    print(medians, "\n")

    print("5. Standard deviations of each variable by species\n")
    stds = calculate_std(iris_df)
    print(stds, "\n")

    print("6. Species similarity comparison\n")
    similarity = calculate_similarity(iris_df)
    print(similarity, "\n")

    most_similar = similarity.iloc[0]
    least_similar = similarity.iloc[-1]

    print("Most similar species:", most_similar["species_1"], "and", most_similar["species_2"])
    print("Least similar species:", least_similar["species_1"], "and", least_similar["species_2"])

if __name__ == "__main__":
    main()

