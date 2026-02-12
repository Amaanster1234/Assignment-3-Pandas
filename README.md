Purpose

This project uses Fisher’s Iris dataset to practice heterogeneous data analysis using the Pandas library in Python. The goal is to combine two separate datasets containing sepal and petal measurements into a single DataFrame and perform statistical analysis to compare iris species.

How to Run

Ensure the following files are in the same folder:
main.py
Sepal_Data.csv
Petal_Data.csv

Install required libraries:
pip install pandas numpy

Run the program:
python main.py


The program will output all required analysis directly to the terminal.

Program Design and Implementation
The program is structured using functions to organize each required task.

Data Processing

The load_and_combine() function:
Loads both CSV files using pd.read_csv()
Cleans column names if necessary
Merges the datasets using pd.merge() on sample_id and species
Reorders columns to match assignment requirements
The final combined DataFrame contains:
    sample_id
    species
    petal_length
    petal_width
    sepal_length
    sepal_width

Statistical Analysis
The program performs the following analyses:

Correlation Analysis
Uses .corr() to compute correlations between the four numeric measurement variables
Outputs the six unique pairwise comparisons

Mean Calculation
Uses groupby("species").mean() to compute the average of each variable for each species

Median Calculation
Uses groupby("species").median() to compute the median of each variable for each species

Standard Deviation
Uses groupby("species").std() to compute variability within each species

Species Similarity Comparison
Similarity is measured by calculating the Euclidean distance between the mean measurement vectors of each species.

The smallest distance represents the most similar species.

The largest distance represents the least similar species.

This method provides a numerical way to compare species based on their average physical measurements.