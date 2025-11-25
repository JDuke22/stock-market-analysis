import pandas as pd
# Define the raw data url
url = 'https://raw.githubusercontent.com/gchandra10/filestorage/refs/heads/main/stock_market.csv'
# Read the CSV file
df = pd.read_csv(url)
# Preview the first 5 rows
print("Preview:")
print(df.head())
# Show the dimensions of the dataset
print("\nShape:")
print(f"Table contains {df.shape[0]} rows and {df.shape[1]} columns.")
#Display the datatype opf each column
print(f"\n Schema (Data Types):")
print(df.dtypes)
# Creat the Null value summary
print(f"\n Null Summary:")
#Build the dataframe showing null count and percentage for each column
null_summary = pd.DataFrame({
    'Column': df.columns,
    'Null_Count': df.isnull().sum(),
    'Null_Percentage': (df.isnull().sum() / len(df) * 100).round(2)
})
#Display the null summary
print(null_summary)