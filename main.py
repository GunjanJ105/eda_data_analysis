from src.data_cleaning import load_data, clean_data

df = load_data("sales_data.csv")
df = clean_data(df)

print(df.head())