import pandas as pd

def calculate_summary(df):
    incomes = df[df['Transaction Type'] == 'Income']['Amount'].sum()
    expenses = df[df['Transaction Type'] == 'Expense']['Amount'].sum()
    net_savings = incomes - expenses
    
    expense_df = df[df['Transaction Type'] == 'Expense']
    
    if not expense_df.empty:
        highest_category = expense_df.groupby('Category')['Amount'].sum().idxmax()
        highest_category_val = expense_df.groupby('Category')['Amount'].sum().max()
        average_transaction = expense_df['Amount'].mean()
    else:
        highest_category = "None"
        highest_category_val = 0
        average_transaction = 0

    return {
        'total_income': incomes,
        'total_expense': expenses,
        'net_savings': net_savings,
        'highest_expense_category': highest_category,
        'highest_expense_category_amount': highest_category_val,
        'average_transaction_amount': average_transaction
    }

def monthly_spending_trend(df):
    expense_df = df[df['Transaction Type'] == 'Expense']
    return expense_df.groupby(['Year', 'Month Number', 'Month'])['Amount'].sum().reset_index()

def category_wise_totals(df):
    expense_df = df[df['Transaction Type'] == 'Expense']
    return expense_df.groupby('Category')['Amount'].sum().reset_index().sort_values(by='Amount', ascending=False)

def payment_method_usage(df):
    return df['Payment Method'].value_counts().reset_index()

def detect_overspending(df):
    summary = calculate_summary(df)
    total_expense = summary['total_expense']
    
    alerts = []
    
    # Monthly expense exceeds income
    monthly_summary = df.groupby(['Year', 'Month Number', 'Transaction Type'])['Amount'].sum().unstack(fill_value=0).reset_index()
    if 'Income' not in monthly_summary.columns:
        monthly_summary['Income'] = 0
    if 'Expense' not in monthly_summary.columns:
        monthly_summary['Expense'] = 0
        
    for _, row in monthly_summary.iterrows():
        if row['Expense'] > row['Income'] and row['Income'] > 0:
            alerts.append(f"Overspending in month {row['Month Number']}/{row['Year']}: Expenses ({row['Expense']:.2f}) exceeded Income ({row['Income']:.2f}).")
            
    # Category exceeds 35% of total spending
    cat_totals = category_wise_totals(df)
    for _, row in cat_totals.iterrows():
        if total_expense > 0 and (row['Amount'] / total_expense) > 0.35:
            percent = (row['Amount'] / total_expense) * 100
            alerts.append(f"High spending in category '{row['Category']}': {percent:.1f}% of total expenses.")
            
    return alerts
