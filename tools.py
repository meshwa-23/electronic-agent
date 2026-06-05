import pandas as pd
import os

print("TOOLS LOADED FROM:")
print(os.path.abspath(__file__))

products = pd.read_excel(
    "data/showroom_data.xlsx",
    sheet_name="products"
)

# Search Products
def search_product(category):


    result = products[
        products["Category"].str.contains(
            category,
            case=False,
            na=False
        )
    ]

    if result.empty:
        return "No products found."

    output = f"Available {category}s\n\n"

    for i, (_, row) in enumerate(result.iterrows(), start=1):

        output += (
            f"{i}. {row['ProductName']}\n"
            f"   Brand : {row['Brand']}\n"
            f"   Price : ₹{row['Price']:,}\n"
            f"   Stock : {row['Stock']}\n"
            f"   Rating: {row['Rating']}⭐\n\n"
        )

    return output


# Check Stock
def check_stock(product):

    result = products[
        products["ProductName"].str.contains(
            product,
            case=False,
            na=False
        )
    ]

    if result.empty:
        return "Product not found."

    row = result.iloc[0]

    return (
        f"Product : {row['ProductName']}\n"
        f"Brand   : {row['Brand']}\n"
        f"Price   : ₹{row['Price']:,}\n"
        f"Stock   : {row['Stock']}"
    )


# Generate Quote
def generate_quote(product):

    result = products[
        products["ProductName"].str.contains(
            product,
            case=False,
            na=False
        )
    ]

    if result.empty:
        return "Product not found."

    row = result.iloc[0]

    return (
        f"QUOTATION\n\n"
        f"Product : {row['ProductName']}\n"
        f"Brand   : {row['Brand']}\n"
        f"Price   : ₹{row['Price']:,}\n"
        f"GST     : Included\n\n"
        f"Total Amount : ₹{row['Price']:,}"
    )