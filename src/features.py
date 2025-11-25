import pandas as pd
from sklearn.preprocessing import StandardScaler

def extract_features(df):
    """
    Extracts features for clustering:
    - total_cases_per_million
    - total_deaths_per_million
    - new_cases_smoothed_per_million (proxy for growth rate/spread intensity)
    
    Returns:
        df_clean: DataFrame with rows containing valid features
        X_scaled: Scaled feature matrix
    """
    features = ['total_cases_per_million', 'total_deaths_per_million', 'new_cases_smoothed_per_million']
    
    # Ensure columns exist
    missing_cols = [col for col in features if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing columns in dataframe: {missing_cols}")

    # Drop rows with missing values in these columns
    # We also need 'country' and 'continent' for visualization later, so keep them
    df_clean = df.dropna(subset=features + ['country', 'continent']).copy()
    
    # Filter out rows where continent is missing (usually aggregates like 'World', 'Asia')
    # We only want countries
    df_clean = df_clean[df_clean['continent'].notna()]

    if df_clean.empty:
        raise ValueError("No data remaining after filtering missing values.")

    # Select features
    X = df_clean[features]
    
    # Normalize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return df_clean, X_scaled
