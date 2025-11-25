import pandas as pd
try:
    df = pd.read_csv('data/compact.csv')
    india_rows = df[df['country'] == 'India']
    if not india_rows.empty:
        print("Found India")
        print(india_rows.head())
    else:
        print("India not found. Searching for similar...")
        print(df[df['country'].str.contains('India', na=False, case=False)]['country'].unique())
except Exception as e:
    print(e)
