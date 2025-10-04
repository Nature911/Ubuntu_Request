# Analyzing Data with Pandas and Visualizing Results with Matplotlib

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# ----------------------------
# Task 1: Load and Explore Dataset
# ----------------------------

# Load iris dataset
iris = load_iris(as_frame=True)
df = iris.frame  # Convert to pandas DataFrame
df['species'] = df['target'].map(dict(enumerate(iris.target_names)))

print("First 5 rows of dataset:")
display(df.head())

print("\n Dataset info:")
print(df.info())

print("\n Missing values check:")
print(df.isnull().sum())

# ----------------------------
# Task 2: Basic Data Analysis
# ----------------------------

print("\n Descriptive statistics:")
display(df.describe())

# Group by species and compute mean
grouped = df.groupby("species").mean()
print("\n Mean values by species:")
display(grouped)

# ----------------------------
# Task 3: Data Visualization
# ----------------------------

# 1. Line chart (showing petal length trend across dataset index for each species)
plt.figure(figsize=(8, 5))
for sp in df['species'].unique():
    subset = df[df['species'] == sp]
    plt.plot(subset.index, subset['petal length (cm)'], label=sp)
plt.title("Petal Length Trend by Species")
plt.xlabel("Index")
plt.ylabel("Petal Length (cm)")
plt.legend()
plt.show()

# 2. Bar chart (average sepal length per species)
plt.figure(figsize=(6, 4))
sns.barplot(x="species", y="sepal length (cm)", data=df, ci=None, palette="viridis")
plt.title("Average Sepal Length by Species")
plt.xlabel("Species")
plt.ylabel("Sepal Length (cm)")
plt.show()

# 3. Histogram (distribution of petal width)
plt.figure(figsize=(6, 4))
plt.hist(df["petal width (cm)"], bins=15, color="skyblue", edgecolor="black")
plt.title("Distribution of Petal Width")
plt.xlabel("Petal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (Sepal length vs Sepal width, colored by species)
plt.figure(figsize=(6, 5))
sns.scatterplot(x="sepal length (cm)", y="sepal width (cm)", hue="species", data=df, palette="deep")
plt.title("Sepal Length vs Sepal Width")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.legend()
plt.show()

# ----------------------------
# Findings / Observations
# ----------------------------
print("\n📌 Observations:")
print("- Setosa flowers generally have smaller petal lengths and widths compared to Versicolor and Virginica.")
print("- Sepal length is highest in Virginica, followed by Versicolor, then Setosa.")
print("- Petal width distribution shows clear separation between Setosa and the other two species.")
