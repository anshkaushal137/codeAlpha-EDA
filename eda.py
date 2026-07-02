import pandas as pd

# Load dataset

df = pd.read_csv("titanic.csv")

# Show first 5 rows

print("First 5 Rows:")

print(df.head())

# Dataset information

print("\nDataset Info:")

print(df.info())

# Missing values

print("\nMissing Values:")

print(df.isnull().sum())

# Statistical summary

print("\nStatistics:")

print(df.describe())

# Number of passengers survived

print("\nSurvival Count:")

print(df["Survived"].value_counts())
import matplotlib.pyplot as plt

# Survival Count Graph
df["Survived"].value_counts().plot(kind="bar")

plt.title("Survival Count")
plt.xlabel("Survived")
plt.ylabel("Number of Passengers")

plt.show()