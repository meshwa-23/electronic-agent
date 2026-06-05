import pandas as pd

df = pd.read_excel(
    "data/showroom_data.xlsx",
    sheet_name="products"
)

print(df.columns.tolist())