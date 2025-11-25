import pandas as pd

#Load the cleanr parquet file
df = pd.read_parquet('data/cleaned.parquet')
#Ensure proper datatypes for date and numeric columns
df['trade_date'] = pd.to_datetime(df['trade_date'])
df['close_price'] = pd.to_numeric(df['close_price'], errors='coerce')
df['open_price'] = pd.to_numeric(df['open_price'], errors='coerce')
df['volume'] = pd.to_numeric(df['volume'], errors='coerce')

# Agg 1: Daily avg close by ticker
df.groupby(['trade_date', 'ticker'])['close_price'].mean().reset_index().to_parquet('data/agg1.parquet', index=False)

# Agg 2: Avg volume by sector
df.groupby('sector')['volume'].mean().reset_index().to_parquet('data/agg2.parquet', index=False)

# Agg 3: Daily return by ticker
df.assign(daily_return=((df['close_price'] - df['open_price']) / df['open_price'] * 100).round(2))[['trade_date', 'ticker', 'daily_return']].to_parquet('data/agg3.parquet', index=False)

print("Done!")