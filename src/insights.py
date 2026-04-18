import os
from src.analysis import (
    calculate_summary,
    monthly_spending_trend,
    payment_method_usage,
    detect_overspending
)
from src.utils import format_currency, ensure_directories_exist


def generate_insights(df):
    ensure_directories_exist()

    summary = calculate_summary(df)
    monthly_trend = monthly_spending_trend(df)
    pm_usage = payment_method_usage(df)
    alerts = detect_overspending(df)

    # Most expensive month
    if not monthly_trend.empty:
        max_row = monthly_trend.loc[monthly_trend['Amount'].idxmax()]
        most_expensive_month = f"{max_row['Month']} {max_row['Year']}"
        most_expensive_amount = max_row['Amount']
    else:
        most_expensive_month = "N/A"
        most_expensive_amount = 0

    # Most used payment method
    if not pm_usage.empty:
        most_used_pm = pm_usage.iloc[0]['Payment Method']
    else:
        most_used_pm = "N/A"

    insights = [
        "FINANCIAL INSIGHTS REPORT",
        "=" * 50,
        "",
        f"Total Income: {format_currency(summary['total_income'])}",
        f"Total Expenses: {format_currency(summary['total_expense'])}",
        f"Net Savings: {format_currency(summary['net_savings'])}",
        f"Average Transaction Amount: {format_currency(summary['average_transaction_amount'])}",
        "",
        "KEY FINDINGS",
        "-" * 50,
        f"Highest Spending Category: {summary['highest_expense_category']} "
        f"({format_currency(summary['highest_expense_category_amount'])})",
        f"Most Expensive Month: {most_expensive_month} "
        f"({format_currency(most_expensive_amount)})",
        f"Most Used Payment Method: {most_used_pm}",
        "",
        "OVERSPENDING ALERTS",
        "-" * 50
    ]

    if alerts:
        for alert in alerts:
            insights.append(f"- {alert}")
    else:
        insights.append("- No overspending detected.")

    insights.extend([
        "",
        "SUGGESTIONS FOR IMPROVEMENT",
        "-" * 50
    ])

    if summary['total_expense'] > summary['total_income']:
        insights.append(
            "- Your expenses are greater than your income. "
            "Reduce discretionary categories such as shopping, entertainment, or travel."
        )
    elif summary['total_income'] > 0 and summary['net_savings'] < summary['total_income'] * 0.2:
        insights.append(
            "- Your savings rate is below 20%. Consider following the 50/30/20 budgeting rule."
        )
    else:
        insights.append(
            "- Your savings rate looks healthy. Continue monitoring your spending patterns."
        )

    if summary['highest_expense_category'] != "None":
        insights.append(
            f"- Review spending in '{summary['highest_expense_category']}' "
            "to identify possible cost reductions."
        )

    report = "\n".join(insights)

    os.makedirs("outputs", exist_ok=True)

    filepath = os.path.join("outputs", "insights.txt")
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"Insights report generated successfully: {filepath}")

    return report