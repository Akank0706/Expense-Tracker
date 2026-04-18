import pandas as pd
import matplotlib.pyplot as plt
import seaborn as plt_sns
import os
from src.utils import save_chart, ensure_directories_exist

def set_style():
    plt.style.use('default')
    plt_sns.set_theme(style="whitegrid", palette="muted")
    plt.rcParams['font.family'] = 'sans-serif'

def generate_category_bar_chart(df):
    set_style()
    expense_df = df[df['Transaction Type'] == 'Expense']
    cat_totals = expense_df.groupby('Category')['Amount'].sum().sort_values(ascending=False).reset_index()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    plt_sns.barplot(data=cat_totals, x='Amount', y='Category', ax=ax, color='#4A90E2')
    ax.set_title('Total Expenses by Category', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Amount ($)')
    ax.set_ylabel('')
    plt.tight_layout()
    save_chart(fig, 'category_bar.png')

def generate_expense_pie_chart(df):
    set_style()
    expense_df = df[df['Transaction Type'] == 'Expense']
    cat_totals = expense_df.groupby('Category')['Amount'].sum()
    
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(cat_totals, labels=cat_totals.index, autopct='%1.1f%%', startangle=90, colors=plt_sns.color_palette('pastel'))
    ax.set_title('Expense Distribution', fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    save_chart(fig, 'expense_distribution.png')

def generate_monthly_trend_chart(df):
    set_style()
    monthly = df.groupby(['Year', 'Month Number', 'Month', 'Transaction Type'])['Amount'].sum().reset_index()
    monthly = monthly.sort_values(['Year', 'Month Number'])
    
    fig, ax = plt.subplots(figsize=(12, 6))
    plt_sns.lineplot(data=monthly, x='Month', y='Amount', hue='Transaction Type', marker='o', ax=ax)
    ax.set_title('Monthly Income vs Expense', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Month')
    ax.set_ylabel('Amount ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_chart(fig, 'monthly_trend.png')

def generate_payment_method_chart(df):
    set_style()
    pm_counts = df['Payment Method'].value_counts().reset_index()
    pm_counts.columns = ['Payment Method', 'Count']
    
    fig, ax = plt.subplots(figsize=(8, 5))
    plt_sns.barplot(data=pm_counts, x='Payment Method', y='Count', ax=ax, palette='Blues_r')
    ax.set_title('Payment Method Usage', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('')
    ax.set_ylabel('Number of Transactions')
    plt.tight_layout()
    save_chart(fig, 'payment_methods.png')

def generate_spending_heatmap(df):
    set_style()
    expense_df = df[df['Transaction Type'] == 'Expense']
    heatmap_data = expense_df.pivot_table(values='Amount', index='Weekday', columns='Month Number', aggfunc='sum', fill_value=0)
    
    days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    heatmap_data = heatmap_data.reindex(days_order)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    plt_sns.heatmap(heatmap_data, cmap='YlGnBu', annot=False, linewidths=0.5, ax=ax)
    ax.set_title('Spending Intensity by Weekday and Month', fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    save_chart(fig, 'spending_heatmap.png')

def generate_all_charts(df):
    ensure_directories_exist()
    generate_category_bar_chart(df)
    generate_expense_pie_chart(df)
    generate_monthly_trend_chart(df)
    generate_payment_method_chart(df)
    generate_spending_heatmap(df)
    print("All charts generated and saved to outputs/charts/")
