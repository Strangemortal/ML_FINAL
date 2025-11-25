import pandas as pd
import os

def load_data(filepath="data/compact.csv"):
    """Loads the COVID dataset."""
    # Check relative path first
    if not os.path.exists(filepath):
        # Fallback to absolute path if running from src or root
        # Assuming script might be run from root or src
        # Try to find data folder relative to this file
        base_dir = os.path.dirname(os.path.abspath(__file__))
        # Check up to 2 levels up
        potential_paths = [
            os.path.join(base_dir, "../data/compact.csv"),
            os.path.join(base_dir, "../../data/compact.csv"),
            os.path.join(os.getcwd(), "data/compact.csv")
        ]
        
        found = False
        for p in potential_paths:
            if os.path.exists(p):
                filepath = p
                found = True
                break
        
        if not found:
            raise FileNotFoundError(f"Could not find data/compact.csv. Searched in {potential_paths}")

    print(f"Loading data from {filepath}...")
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    return df

def filter_by_date(df, date):
    """Filters dataframe by a specific date."""
    target_date = pd.to_datetime(date)
    # If date not in dataset, find nearest or return empty? 
    # For now, exact match.
    return df[df['date'] == target_date].copy()

def get_latest_date(df):
    """Returns the latest date in the dataframe."""
    return df['date'].max()

def get_latest_valid_date(df, required_columns, min_countries=50):
    """
    Finds the latest date where at least `min_countries` have non-null values 
    for all `required_columns`.
    """
    # Sort by date descending
    dates = df['date'].unique()
    # DatetimeArray might not have .sort(), use sorted() or np.sort()
    dates = sorted(dates, reverse=True)
    
    # Check every 7 days to speed up
    for i in range(0, len(dates), 7):
        date = dates[i]
        day_data = df[df['date'] == date]
        # Check if enough countries have data for all required columns
        valid_count = day_data.dropna(subset=required_columns).shape[0]
        
        if valid_count >= min_countries:
            return date
            
    # If not found in weekly check, try exhaustive search on the last 30 days
    # (This part is just a fallback, likely the weekly check will find something)
    for date in dates[:30]:
         day_data = df[df['date'] == date]
         valid_count = day_data.dropna(subset=required_columns).shape[0]
         if valid_count >= min_countries:
             return date

    return None
