import pandas as pd

xls = pd.ExcelFile("data/showroom_data.xlsx")

print(xls.sheet_names)