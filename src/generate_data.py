import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
from src.utils import ensure_directories_exist

def generate_expense_data(num_records=1000):
    ensure_directories_exist()
    np.random.seed(42)
    
    categories = ['Food', 'Travel', 'Rent', 'Shopping', 'Bills', 'Entertainment', 'Healthcare', 'Education', 'Salary', 'Investment']
    payment_methods = ['Cash', 'UPI', 'Credit Card', 'Debit Card', 'Net Banking']
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)
    date_range = (end_date - start_date).days
    
    dates = [start_date + timedelta(days=np.random.randint(0, date_range)) for _ in range(num_records)]
    dates.sort()
    
    data = []
    for date in dates:
        category = np.random.choice(categories, p=[0.2, 0.1, 0.05, 0.15, 0.1, 0.1, 0.05, 0.05, 0.1, 0.1])
        
        # Determine transaction type and realistic amount ranges
        if category == 'Salary':
            transaction_type = 'Income'
            amount = np.random.uniform(4000, 9000)
            description = 'Monthly Salary'
        elif category == 'Investment':
            transaction_type = 'Expense' 
            amount = np.random.uniform(500, 2000)
            description = 'Investment Deposit'
        elif category == 'Rent':
            transaction_type = 'Expense'
            amount = np.random.uniform(1000, 2500)
            description = 'Monthly Rent Payment'
        elif category == 'Food':
            transaction_type = 'Expense'
            amount = np.random.uniform(15, 100)
            description = 'Food and Groceries'
        elif category == 'Travel':
            transaction_type = 'Expense'
            amount = np.random.uniform(20, 300)
            description = 'Commute and Travel'
        else:
            transaction_type = 'Expense'
            amount = np.random.uniform(20, 600)
            description = f'{category} Expenses'
            
        payment_method = np.random.choice(payment_methods)
        
        data.append({
            'Date': date.strftime('%Y-%m-%d'),
            'Category': category,
            'Description': description,
            'Amount': round(amount, 2),
            'Payment Method': payment_method,
            'Transaction Type': transaction_type
        })
        
    df = pd.DataFrame(data)
    output_path = 'data/raw/expenses.csv'
    df.to_csv(output_path, index=False)
    print(f"Generated {num_records} records and saved to {output_path}")
    return df

if __name__ == "__main__":
    generate_expense_data()
