import pandas as pd
import numpy as np
import random

random.seed(42)  # makes results same every time you run
np.random.seed(42)

customers = []
for i in range(1, 201):  # create 200 customers
  profile = random.choice(["high_spender", "bargain_hunter", "window_shopper", "loyal"])

  if profile == "high_spender":
    purchases, spent, views, clicks, discounts, days = random.randint(10,30), round(random.uniform(5000,20000),2), random.randint(30,80), random.randint(50,150), random.randint(0,2), random.randint(20,30)
  elif profile == "bargain_hunter":
    purchases, spent, views, clicks, discounts, days = random.randint(5,15), round(random.uniform(500,3000),2), random.randint(60,150), random.randint(100,300), random.randint(5,15), random.randint(15,28)
  elif profile == "window_shopper":
    purchases, spent, views, clicks, discounts, days = random.randint(0,3), round(random.uniform(0,500),2), random.randint(80,200), random.randint(50,200), random.randint(0,3), random.randint(5,20)
  else:  # loyal
    purchases, spent, views, clicks, discounts, days = random.randint(15,40), round(random.uniform(2000,8000),2), random.randint(40,100), random.randint(60,180), random.randint(1,5), random.randint(25,30)

  customers.append({"customer_id": f"CUST_{i:04d}", "total_purchases": purchases, "total_spent": spent, "page_views": views, "clicks": clicks, "discounts_used": discounts, "days_active": days})

pd.DataFrame(customers).to_csv("data/customers.csv", index=False)
print("Generated 200 customer records → data/customers.csv")