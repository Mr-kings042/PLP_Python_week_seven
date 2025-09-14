import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('iris.csv', header=None, names=[
    'sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species'
])

# Display the first few rows
print("First 5 rows:")
print(df.head())

# Explore the structure
print("\nData types:")
print(df.dtypes)

print("\nMissing values per column:")
print(df.isnull().sum())

# Clean the dataset (drop rows with missing values)
df_clean = df.dropna()
print("\nRows after dropping missing values:", len(df_clean))

# Basic statistics of numerical columns
print("\nBasic statistics (describe):")
print(df_clean.describe())

# Group by species and compute mean of numerical columns
print("\nMean values by species:")
print(df_clean.groupby('species').mean(numeric_only=True))

# Identify patterns or interesting findings
print("\nObservations:")
species_means = df_clean.groupby('species').mean(numeric_only=True)
for species, row in species_means.iterrows():
    print(f"{species}:")
    print(f"  Avg Sepal Length: {row['sepal_length']:.2f}")
    print(f"  Avg Sepal Width: {row['sepal_width']:.2f}")
    print(f"  Avg Petal Length: {row['petal_length']:.2f}")
    print(f"  Avg Petal Width: {row['petal_width']:.2f}")
    print()

print("Pattern: Iris-setosa has the smallest petal measurements, while Iris-virginica has the largest. Sepal measurements also increase from setosa to virginica.")

# 1. Line chart: sepal length across sample index (not time-series, but shows trend)
plt.figure(figsize=(10, 5))
plt.plot(df_clean.index, df_clean['sepal_length'], label='Sepal Length')
plt.title('Sepal Length Across Samples')
plt.xlabel('Sample Index')
plt.ylabel('Sepal Length (cm)')
plt.legend()
plt.tight_layout()
plt.show()

# 2. Bar chart: average petal length per species
species_means = df_clean.groupby('species')['petal_length'].mean()
plt.figure(figsize=(8, 5))
species_means.plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title('Average Petal Length per Species')
plt.xlabel('Species')
plt.ylabel('Average Petal Length (cm)')
plt.tight_layout()
plt.show()

# 3. Histogram: distribution of sepal width
plt.figure(figsize=(8, 5))
plt.hist(df_clean['sepal_width'], bins=20, color='purple', edgecolor='black')
plt.title('Distribution of Sepal Width')
plt.xlabel('Sepal Width (cm)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# 4. Scatter plot: sepal length vs petal length, colored by species
plt.figure(figsize=(8, 5))
for species in df_clean['species'].unique():
    subset = df_clean[df_clean['species'] == species]
    plt.scatter(subset['sepal_length'], subset['petal_length'], label=species)
plt.title('Sepal Length vs Petal Length by Species')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend()
plt.tight_layout()
plt.show()