
# Tsk 1
# iris_data_exploration.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the dataset
iris = sns.load_dataset('iris')  # Alternatively, use pd.read_csv('iris.csv') if you have a local file

# 2. Display the first few rows
print("First 5 rows of the dataset:")
print(iris.head())

# 3. Explore the structure
print("\nDataset Info:")
print(iris.info())

print("\nSummary Statistics:")
print(iris.describe())

# 4. Check for missing values
print("\nMissing Values:")
print(iris.isnull().sum())

# 5. Clean the dataset (drop rows with missing values if any)
iris_cleaned = iris.dropna()
print(f"\nDataset shape after cleaning: {iris_cleaned.shape}")

# 6. Visualizations
# Pairplot to visualize relationships
sns.pairplot(iris_cleaned, hue='species')
plt.suptitle("Pairplot of Iris Features", y=1.02)
plt.show()

# Boxplot for feature distributions
plt.figure(figsize=(10, 6))
sns.boxplot(data=iris_cleaned.drop(columns='species'))
plt.title("Boxplot of Iris Features")
plt.show()

# 7. Findings
print("\nObservations:")
print("- The dataset contains 150 samples across 3 species: setosa, versicolor, and virginica.")
print("- No missing values were found.")
print("- Setosa species tends to have smaller petal lengths and widths compared to the others.")
print("- Versicolor and virginica show more overlap in feature space, especially in sepal dimensions.")


# Task 2
# iris_data_exploration.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the dataset
iris = sns.load_dataset('iris')  # Alternatively, use pd.read_csv('iris.csv') if you have a local file

# 2. Display the first few rows
print("First 5 rows of the dataset:")
print(iris.head())

# 3. Explore the structure
print("\nDataset Info:")
print(iris.info())

print("\nSummary Statistics:")
print(iris.describe())

# 4. Check for missing values
print("\nMissing Values:")
print(iris.isnull().sum())

# 5. Clean the dataset (drop rows with missing values if any)
iris_cleaned = iris.dropna()
print(f"\nDataset shape after cleaning: {iris_cleaned.shape}")

# 6. Visualizations
# Pairplot to visualize relationships
sns.pairplot(iris_cleaned, hue='species')
plt.suptitle("Pairplot of Iris Features", y=1.02)
plt.show()

# Boxplot for feature distributions
plt.figure(figsize=(10, 6))
sns.boxplot(data=iris_cleaned.drop(columns='species'))
plt.title("Boxplot of Iris Features")
plt.show()

# 7. Findings
print("\nObservations:")
print("- The dataset contains 150 samples across 3 species: setosa, versicolor, and virginica.")
print("- No missing values were found.")
print("- Setosa species tends to have smaller petal lengths and widths compared to the others.")
print("- Versicolor and virginica show more overlap in feature space, especially in sepal dimensions.")

# Task 3
# iris_data_exploration.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the dataset
iris = sns.load_dataset('iris')  # Alternatively, use pd.read_csv('iris.csv') if you have a local file

# 2. Display the first few rows
print("First 5 rows of the dataset:")
print(iris.head())

# 3. Explore the structure
print("\nDataset Info:")
print(iris.info())

print("\nSummary Statistics:")
print(iris.describe())

# 4. Check for missing values
print("\nMissing Values:")
print(iris.isnull().sum())

# 5. Clean the dataset (drop rows with missing values if any)
iris_cleaned = iris.dropna()
print(f"\nDataset shape after cleaning: {iris_cleaned.shape}")

# 6. Visualizations
# Pairplot to visualize relationships
sns.pairplot(iris_cleaned, hue='species')
plt.suptitle("Pairplot of Iris Features", y=1.02)
plt.show()

# Boxplot for feature distributions
plt.figure(figsize=(10, 6))
sns.boxplot(data=iris_cleaned.drop(columns='species'))
plt.title("Boxplot of Iris Features")
plt.show()

# 7. Findings
print("\nObservations:")
print("- The dataset contains 150 samples across 3 species: setosa, versicolor, and virginica.")
print("- No missing values were found.")
print("- Setosa species tends to have smaller petal lengths and widths compared to the others.")
print("- Versicolor and virginica show more overlap in feature space, especially in sepal dimensions.")
