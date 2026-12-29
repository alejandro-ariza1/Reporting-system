import pandas as pd
import random
from datetime import datetime, timedelta

#CREATES DATA AT RANDOM FROM THE CHOICES BELOW

products = [
    ("Laptop", "Electronics", 800),
    ("Headphones", "Electronics", 50),
    ("Monitor", "Electronics", 220),
    ("Wireless Mouse", "Electronics", 25),
    ("Desk", "Furniture", 150),
    ("Chair", "Furniture", 75),
    ("Bookshelf", "Furniture", 110),
    ("Desk Lamp", "Home Office", 35),
    ("Notebook Set", "Stationery", 12),
]

regions = ["London", "Manchester", "Birmingham", "Leeds", "Bristol", "Edinburgh"]
start_date = datetime(2026, 1, 1)

rows = []
for order_id in range(1001, 1251):  # Generates 250 orders
    product, category, price = random.choice(products)
    region = random.choice(regions)
    quantity = random.randint(1, 5)
    random_days = random.randint(0, 180)  # Spans Jan to June 2026
    order_date = (start_date + timedelta(days=random_days)).strftime("%d/%m/%Y")

    rows.append([order_id, order_date, product, category, region, quantity, price])

df = pd.DataFrame(rows, columns=["Order ID", "Date", "Product", "Category", "Region", "Quantity", "Price"])
df.to_csv("sales_data.csv", index=False)
print("sales_data.csv created successfully!")
