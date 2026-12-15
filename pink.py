import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
df = pd.read_csv('your_dataset.csv')

# 2. Explore Data
print("--- First 5 Rows ---")
print(df.head())

print("\n--- Dataset Summary ---")
print(df.info())

print("\n--- Descriptive Statistics ---")
print(df.describe())

# 3. Data Cleaning
# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Drop duplicates & fill missing numeric values with median
df = df.drop_duplicates()
numeric_cols = df.select_dtypes(include=[np.number]).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())

# 4. Grouping & Aggregation
# Example: Grouping by a categorical column to calculate averages
# summary_stats = df.groupby('category_column')[numeric_cols].mean()

# 5. Data Visualization
plt.figure(figsize=(8, 5))
sns.histplot(df[numeric_cols[0]], kde=True)
plt.title(f'Distribution of {numeric_cols[0]}')
plt.xlabel(numeric_cols[0])
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()
