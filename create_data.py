import pandas as pd
import random
from datetime import datetime, timedelta

# 1. Kuch professional categories aur settings
categories = ['Food', 'Rent', 'Transport', 'Entertainment', 'Shopping', 'Bills', 'Investment']
modes = ['UPI', 'Cash', 'Credit Card', 'Net Banking']

data = []

# 2. Pichle 100 din ka data generate karna
for i in range(200):  # 200 rows ka data
    date = datetime.now() - timedelta(days=random.randint(0, 100))
    data.append({
        'Date': date.strftime('%Y-%m-%d'),
        'Category': random.choice(categories),
        'Amount': random.randint(100, 15000),
        'Payment_Mode': random.choice(modes),
        'Description': 'Transaction ' + str(i+1)
    })

# 3. CSV file mein save karna
df = pd.DataFrame(data)
df.to_csv('data/expenses.csv', index=False)

print("✅ Professional Data taiyar hai! 'data/expenses.csv' check karein.")