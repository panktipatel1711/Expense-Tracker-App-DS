import pandas as pd
from faker import Faker
import random
import os

fake = Faker()

def generate_synthetic_data(n=500):
    """Professional synthetic data generation."""
    categories = ['Food', 'Rent', 'Transport', 'Entertainment', 'Shopping', 'Utilities', 'Investment']
    payment_modes = ['UPI', 'Credit Card', 'Cash', 'Net Banking']
    
    data = []
    for _ in range(n):
        data.append({
            'Date': fake.date_between(start_date='-90d', end_date='today'),
            'Category': random.choice(categories),
            'Amount': round(random.uniform(100.0, 10000.0), 2),
            'Payment_Mode': random.choice(payment_modes)
        })
    
    df = pd.DataFrame(data)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def get_summary_stats(df):
    """Analytics calculations for the dashboard."""
    if df.empty:
        return 0, 0, "N/A"
    total_spend = df['Amount'].sum()
    avg_spend = df['Amount'].mean()
    top_category = df.groupby('Category')['Amount'].sum().idxmax()
    return total_spend, avg_spend, top_category

def save_summary_report(df):
    """Saves a summary report to the output folder."""
    # Output folder check karna (agar nahi hai toh banana)
    if not os.path.exists('output'):
        os.makedirs('output')
        
    total, avg, top_cat = get_summary_stats(df)
    
    with open('output/summary_report.txt', 'w') as f:
        f.write("--- EXPENSE TRACKER SUMMARY REPORT ---\n")
        f.write(f"Total Expenditure: INR {total:,.2f}\n")
        f.write(f"Average Spending: INR {avg:,.2f}\n")
        f.write(f"Highest Spending Category: {top_cat}\n")
        f.write("--------------------------------------\n")