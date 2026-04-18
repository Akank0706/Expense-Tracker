import os
import pandas as pd
import matplotlib.pyplot as plt

def ensure_directories_exist():
    directories = [
        "data/raw",
        "data/processed",
        "outputs/charts",
        "outputs/reports",
        "images",
        "notebooks"
    ]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def load_data(filepath):
    if os.path.exists(filepath):
        return pd.read_csv(filepath)
    return None

def save_chart(fig, filename):
    filepath = os.path.join("outputs/charts", filename)
    fig.savefig(filepath, bbox_inches='tight', dpi=300)
    plt.close(fig)

def format_currency(amount):
    return f"${amount:,.2f}"
