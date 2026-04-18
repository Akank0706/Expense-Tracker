import pandas as pd
import os
from src.utils import ensure_directories_exist

def preprocess_data(input_path='data/raw/expenses.csv', output_path='data/processed/cleaned_expenses.csv'):
    ensure_directories_exist()
    if not os.path.exists(input_path):
        print(f"File not found: {input_path}")
        return None
        
    df = pd.read_csv(input_path)
    
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Handle missing values
    df = df.dropna(subset=['Date', 'Amount'])
    df['Description'] = df['Description'].fillna('Unknown')
    df['Category'] = df['Category'].fillna('Other')
    df['Payment Method'] = df['Payment Method'].fillna('Unknown')
    
    # Convert types
    df['Date'] = pd.to_datetime(df['Date'])
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df = df.dropna(subset=['Amount'])
    
    # Standardize text formatting
    df['Category'] = df['Category'].str.title()
    df['Payment Method'] = df['Payment Method'].str.title()
    df['Transaction Type'] = df['Transaction Type'].str.title()
    
    # Create new columns
    df['Month'] = df['Date'].dt.strftime('%b %Y')
    df['Year'] = df['Date'].dt.year
    df['Weekday'] = df['Date'].dt.day_name()
    df['Month Number'] = df['Date'].dt.month
    
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")
    return df

if __name__ == "__main__":
    preprocess_data()
