
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n = 200

df = pd.DataFrame({
    "CustomerID": range(1, n+1),
    "Age": np.random.randint(18, 70, n),
    "Tenure": np.random.randint(1, 72, n),
    "MonthlyCharges": np.random.uniform(20, 120, n).round(2),
    "TotalCharges": np.random.uniform(100, 8000, n).round(2),
    "Contract": np.random.choice(["Month-to-month", "One year", "Two year"], n),
    "InternetService": np.random.choice(["DSL", "Fiber optic", "No"], n),
    "Churn": np.random.choice(["Yes", "No"], n, p=[0.30, 0.70])
})

df.loc[[5, 15, 25, 35], "Age"] = np.nan
df.loc[[10, 20, 30], "MonthlyCharges"] = np.nan
df.loc[[12, 22], "Contract"] = np.nan

print("Original Dataset:")
print(df.head())

print("\nDataset Shape:", df.shape)
print("\nDataset Information:")
df.info()

print("\nColumn Names:", df.columns.tolist())

print("\nDuplicate Records:", df.duplicated().sum())
df = df.drop_duplicates()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMissing Value Percentage:")
print((df.isnull().mean() * 100).round(2))

num_cols = df.select_dtypes(include=np.number).columns
cat_cols = df.select_dtypes(include="object").columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

for col in cat_cols:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nNumerical Summary:")
print(df.describe().round(2))

print("\nCategorical Summary:")
print(df.describe(include="object"))

churn_rate = df["Churn"].eq("Yes").mean() * 100
print("\nOverall Churn Rate:", round(churn_rate, 2), "%")

print("\nChurn by Contract:")
print(pd.crosstab(df["Contract"], df["Churn"], normalize="index").mul(100).round(2))

print("\nChurn by Internet Service:")
print(pd.crosstab(df["InternetService"], df["Churn"], normalize="index").mul(100).round(2))

print("\nAverage Customer Details by Churn:")
print(df.groupby("Churn")[["Age", "Tenure", "MonthlyCharges", "TotalCharges"]].mean().round(2))

sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()

sns.countplot(data=df, x="Contract", hue="Churn")
plt.title("Customer Churn by Contract")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

sns.boxplot(data=df, x="Churn", y="Tenure")
plt.title("Tenure Distribution by Churn")
plt.xlabel("Churn")
plt.ylabel("Tenure (Months)")
plt.tight_layout()
plt.show()

sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges by Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.show()

corr = df[["Age", "Tenure", "MonthlyCharges", "TotalCharges"]].corr()

sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

print("\nPattern Analysis:")

df["ChurnFlag"] = df["Churn"].eq("Yes")

print("\nChurn Rate by Contract:")
print(df.groupby("Contract")["ChurnFlag"].mean().mul(100).round(2))

print("\nAverage Tenure by Churn:")
print(df.groupby("Churn")["Tenure"].mean().round(2))

print("\nAverage Monthly Charges by Churn:")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

df.drop(columns=["ChurnFlag"]).to_csv("cleaned_customer_churn.csv", index=False)

print("\nCleaned dataset saved successfully.")
