import os
from src.utils import ensure_directories_exist
from src.generate_data import generate_expense_data
from src.preprocess import preprocess_data
from src.visualization import generate_all_charts
from src.insights import generate_insights

def main():
    print("Starting Expense Tracker Data Pipeline...\n")
    
    print("1. Creating directories...")
    ensure_directories_exist()
    
    print("2. Generating synthetic data...")
    generate_expense_data(1500)
    
    print("3. Preprocessing data...")
    df = preprocess_data()
    
    if df is not None:
        print("4. Running analysis & generating charts...")
        generate_all_charts(df)
        
        print("5. Generating textual insights...")
        insights = generate_insights(df)
        
        print("\nPipeline execution complete.\n")
        print("Summary of Insights:")
        print("-" * 20)
        print(insights)
        print("-" * 20)
        print("\nYou can now run the Streamlit dashboard using: streamlit run dashboard/app.py")
    else:
        print("Pipeline failed during data preprocessing.")

if __name__ == "__main__":
    main()
