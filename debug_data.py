import pandas as pd
import os

def check_data():
    filepath = "data/compact.csv"
    if not os.path.exists(filepath):
        print("File not found")
        return

    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    
    features = ['total_cases_per_million', 'total_deaths_per_million', 'new_cases_smoothed_per_million']
    
    # Group by date and count non-nulls for features
    daily_counts = df.groupby('date')[features].count()
    
    # Print the last 20 days
    print(daily_counts.tail(20))
    
    # Find the latest date with at least 50 countries having data
    valid_days = daily_counts[daily_counts['total_cases_per_million'] > 50]
    if not valid_days.empty:
        print(f"\nLatest date with > 50 countries having 'total_cases_per_million': {valid_days.index.max()}")
    else:
        print("\nNo date found with > 50 countries having data.")

if __name__ == "__main__":
    check_data()
