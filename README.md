# Expense Tracker App using Data Science

A comprehensive, end-to-end data science project that tracks, analyzes, and visualizes personal expenses. Built with Python, Pandas, and Streamlit, this application generates synthetic financial data, performs rigorous data wrangling, extracts actionable insights, and presents them in a highly professional interactive dashboard.

## Overview

This project simulates a real-world financial analytics pipeline. It addresses common financial queries such as understanding spending habits, detecting anomalies (overspending), and tracking income versus expenses. 

## Features

- **Synthetic Data Generation**: Creates up to 1500 realistic financial records with intelligent probability assignment for various categories.
- **Data Preprocessing Pipeline**: Handles missing values, performs deduplication, correct data typing, and extracts useful temporal features.
- **Advanced Analytics**: Computes KPIs (Key Performance Indicators) such as Net Savings, Average Transaction Value, and flags overspending limits.
- **Static Visualizations**: Generates production-ready charts using Matplotlib and Seaborn saved out to professional image formats.
- **Interactive Dashboard**: A highly customized, modern Streamlit UI providing dynamic filtering, KPI cards, and interactive Plotly charts.
- **Automated Insights Report**: Generates a textual summary detailing financial health algorithms.

## Project Structure

```
Expense-Tracker-App/
├── data/
│   ├── raw/
│   └── processed/
├── outputs/
│   ├── charts/
│   ├── reports/
│   └── insights.txt
├── images/
├── src/
│   ├── __init__.py
│   ├── generate_data.py
│   ├── preprocess.py
│   ├── analysis.py
│   ├── visualization.py
│   ├── insights.py
│   └── utils.py
├── dashboard/
│   └── app.py
├── notebooks/
│   └── expense_tracker_analysis.ipynb
├── requirements.txt
├── README.md
├── main.py
└── .gitignore
```

## Technologies Used

- **Language**: Python 3.9+
- **Data Manipulation**: Pandas, NumPy
- **Static Visualization**: Matplotlib, Seaborn
- **Interactive Dashboard**: Streamlit, Plotly Express, Plotly Graph Objects
- **File I/O**: OpenPyXL (for Excel compatibility)

## Installation Steps

1. **Clone the repository** (or download the source code).
2. **Open a terminal** and navigate to the project directory:
   ```bash
   cd Expense-Tracker-App
   ```

3. **Create a virtual environment**:
   * Windows: `python -m venv venv`
   * Mac/Linux: `python3 -m venv venv`

4. **Activate the virtual environment**:
   * Windows: `venv\\Scripts\\activate`
   * Mac/Linux: `source venv/bin/activate`

5. **Install necessary dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

After installation, follow these steps:

1. **Run the data pipeline** (This generates data, cleans it, and builds static charts & text insights):
   * Windows: `python main.py`
   * Mac/Linux: `python3 main.py`

2. **Launch the interactive dashboard**:
   * Windows/Mac/Linux: `streamlit run dashboard/app.py`

## Dashboard Preview
_Include a screenshot of the dashboard in the `images` folder, e.g. `images/dashboard_preview.png`._

## Sample Outputs

- **Insights Report:** Located in `outputs/insights.txt` detailing potential overspending and high-value categories.
- **Static Charts:** Located in `outputs/charts/` containing high-res analytics images.
- **Processed Data:** `data/processed/cleaned_expenses.csv` used directly by the dashboard.

## Future Improvements

- Add robust User Authentication for the web portal.
- Connect to a live database (PostgreSQL/MySQL) instead of flat CSV files.
- Implement Machine Learning for Expense Forecasting (ARIMA/Prophet).
- Implement Plaid API integration to fetch live bank transactions.
