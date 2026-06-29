import pandas as pd

# Load the dataset
df =pd.read_csv("Titanic-Dataset.csv")
# Display the first 5 rows
print(df.head())
print("\nShape of the dataset:")
print(df.shape)
# Information about the dataset
print("\nDataset Informtion:")
df.info()
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Fill missing values for 'Age' with median
df["Age"]=df["Age"].fillna(df["Age"].median())
# Fill missing values for 'Embarked' with mode
df["Embarked"]=df["Embarked"].fillna(df["Embarked"].mode()[0])
# Drop the 'Cabin' column
df.drop("Cabin", axis=1, inplace=True)
# check if missing values are handled
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
from sklearn.preprocessing import LabelEncoder
# Create LabelEncoder object
label_encoder = LabelEncoder()
# Encode Sex column
df["Sex"] = label_encoder.fit_transform(df["Sex"])
# Encode Embarked column
df["Embarked"] = label_encoder.fit_transform(df["Embarked"])
pd.set_option('display.max_columns', None)  # Show all columns
# Display the first 5 rows after encoding
print("\nAfter Encoding:")
print(df.head())
print(df.columns)
df.to_csv("Titanic-Dataset-Cleaned.csv", index=False)
print("Cleaned dataset saved successfully!")
