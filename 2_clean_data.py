import pandas as pd
#Read CSV file from github
df = (pd.read_csv('https://raw.githubusercontent.com/gchandra10/filestorage/refs/heads/main/stock_market.csv')
    #Standardize column namesL strip whitespace, convert to lowercase, replace spaces with underscores
    .rename(columns=lambda x: x.strip().lower().replace(' ', '_'))
    #Strip whitespace frpm string coplumns, leave numeric columns unchanged
    .apply(lambda x: x.str.strip() if x.dtype == "object" else x)
    #Replace common null value representations with pandas NA
    .replace(['', 'NA', 'N/A', 'null', '-'], pd.NA)
    #Convert trade_date to datetime and format as YYYY-MM-DD string
    .assign(date=lambda x: pd.to_datetime(x['trade_date']).dt.strftime('%Y-%m-%d'))
   #convert columns to best possible datatypes
    .convert_dtypes())
#Save cleaned data to parquet format for efficient storage and retrieval
df.to_parquet('data/cleaned.parquet', index=False)