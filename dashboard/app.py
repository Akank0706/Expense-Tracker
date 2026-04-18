import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import sys

# Add parent directory to path to allow importing from src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.analysis import calculate_summary, category_wise_totals, payment_method_usage, detect_overspending

# --- APP CONFIGURATION ---
st.set_page_config(
    page_title="Expense Tracker Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .kpi-card {
        background-color: var(--background-color);
        border: 1px solid var(--secondary-background-color);
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        text-align: center;
    }
    .kpi-title {
        color: #888;
        font-size: 14px;
        text-transform: uppercase;
        font-weight: 600;
        margin-bottom: 5px;
    }
    .kpi-value {
        font-size: 28px;
        font-weight: 700;
        color: var(--text-color);
    }
    .chart-container {
        background-color: var(--background-color);
        border-radius: 10px;
        padding: 15px;
        border: 1px solid var(--secondary-background-color);
        margin-top: 20px;
    }
    .section-title {
        font-weight: 600;
        padding-top: 15px;
        padding-bottom: 10px;
        color: var(--text-color);
    }
</style>
""", unsafe_allow_html=True)

# --- DATA LOADING ---
@st.cache_data
def load_data():
    file_path = "data/processed/cleaned_expenses.csv"
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    else:
        return None

df = load_data()

if df is None:
    st.error("Data not found. Please run 'python main.py' first to generate and process the data.")
    st.stop()

# --- SIDEBAR FILTERS ---
st.sidebar.title("Filters")

# Date Filter
min_date = df['Date'].min().date()
max_date = df['Date'].max().date()
selected_date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)

# Text Search
search_term = st.sidebar.text_input("Search Description")

# Category Filter
categories = ["All"] + list(df['Category'].unique())
selected_category = st.sidebar.selectbox("Category", categories)

# Payment Method Filter
payment_methods = ["All"] + list(df['Payment Method'].unique())
selected_payment = st.sidebar.selectbox("Payment Method", payment_methods)

# Transaction Type Filter
transaction_types = ["All"] + list(df['Transaction Type'].unique())
selected_type = st.sidebar.selectbox("Transaction Type", transaction_types)

# --- APPLY FILTERS ---
filtered_df = df.copy()

if len(selected_date_range) == 2:
    start_date, end_date = selected_date_range
    filtered_df = filtered_df[(filtered_df['Date'].dt.date >= start_date) & (filtered_df['Date'].dt.date <= end_date)]

if search_term:
    filtered_df = filtered_df[filtered_df['Description'].str.contains(search_term, case=False, na=False)]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    
if selected_payment != "All":
    filtered_df = filtered_df[filtered_df['Payment Method'] == selected_payment]

if selected_type != "All":
    filtered_df = filtered_df[filtered_df['Transaction Type'] == selected_type]

# --- MAIN DASHBOARD ---
st.title("Financial Analytics Dashboard")
st.markdown("Monitor expenses, track income, and analyze your financial health.")

# --- KPIs ---
if not filtered_df.empty:
    summary = calculate_summary(filtered_df)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Income</div>
            <div class="kpi-value" style="color: #28a745;">${summary['total_income']:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Expense</div>
            <div class="kpi-value" style="color: #dc3545;">${summary['total_expense']:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        savings_color = "#28a745" if summary['net_savings'] >= 0 else "#dc3545"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Net Savings</div>
            <div class="kpi-value" style="color: {savings_color};">${summary['net_savings']:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Average Transaction</div>
            <div class="kpi-value">${summary['average_transaction_amount']:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # --- ALERTS SECTION ---
    alerts = detect_overspending(filtered_df)
    if alerts:
        with st.expander("System Alerts & Insights", expanded=True):
            for alert in alerts:
                st.warning(alert)

    # --- CHARTS SECTION ---
    col_chart1, col_chart2 = st.columns(2)
    
    expense_data = filtered_df[filtered_df['Transaction Type'] == 'Expense']
    
    with col_chart1:
        st.markdown("<div class='section-title'>Income vs Expense Trend</div>", unsafe_allow_html=True)
        trend_data = filtered_df.groupby(['Year', 'Month Number', 'Month', 'Transaction Type'])['Amount'].sum().reset_index()
        trend_data = trend_data.sort_values(['Year', 'Month Number'])
        
        if not trend_data.empty:
            fig_trend = px.line(trend_data, x='Month', y='Amount', color='Transaction Type', 
                                markers=True, color_discrete_map={'Income': '#28a745', 'Expense': '#dc3545'})
            fig_trend.update_layout(margin=dict(l=0, r=0, t=10, b=0), plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_trend, use_container_width=True)
        else:
            st.info("No trend data available for current filters.")

    with col_chart2:
        st.markdown("<div class='section-title'>Expense Distribution</div>", unsafe_allow_html=True)
        if not expense_data.empty:
            cat_totals = category_wise_totals(filtered_df)
            fig_pie = px.pie(cat_totals, values='Amount', names='Category', hole=0.4, 
                             color_discrete_sequence=px.colors.qualitative.Pastel)
            fig_pie.update_layout(margin=dict(l=0, r=0, t=10, b=0))
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("No expense data available for current filters.")
            
    col_chart3, col_chart4 = st.columns(2)
    
    with col_chart3:
        st.markdown("<div class='section-title'>Expenses by Category</div>", unsafe_allow_html=True)
        if not expense_data.empty:
            fig_bar = px.bar(cat_totals, x='Amount', y='Category', orientation='h', color='Amount', 
                             color_continuous_scale='Blues')
            fig_bar.update_layout(yaxis={'categoryorder':'total ascending'}, margin=dict(l=0, r=0, t=10, b=0))
            st.plotly_chart(fig_bar, use_container_width=True)
            
    with col_chart4:
        st.markdown("<div class='section-title'>Payment Method Usage</div>", unsafe_allow_html=True)
        pm_data = payment_method_usage(filtered_df)
        if not pm_data.empty:
            fig_pm = px.bar(pm_data, x='Payment Method', y='count', color='count', 
                            color_continuous_scale='Mint')
            fig_pm.update_layout(margin=dict(l=0, r=0, t=10, b=0))
            st.plotly_chart(fig_pm, use_container_width=True)
            
    # --- DATA TABLE ---
    st.markdown("<div class='section-title'>Top 10 Largest Expenses</div>", unsafe_allow_html=True)
    if not expense_data.empty:
        top_expenses = expense_data.nlargest(10, 'Amount')[['Date', 'Category', 'Description', 'Amount', 'Payment Method']]
        top_expenses['Date'] = top_expenses['Date'].dt.strftime('%Y-%m-%d')
        top_expenses['Amount'] = top_expenses['Amount'].apply(lambda x: f"${x:,.2f}")
        st.dataframe(top_expenses, use_container_width=True, hide_index=True)
        
    st.markdown("<hr>", unsafe_allow_html=True)
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv,
        file_name='filtered_expenses.csv',
        mime='text/csv',
    )
    
else:
    st.info("No data available for the selected filters.")
