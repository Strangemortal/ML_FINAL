import pandas as pd
import numpy as np
import networkx as nx
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

def calculate_graph_metrics(G):
    """
    Calculates centrality metrics for each node in the graph.
    
    Returns:
        metrics_df: DataFrame with country as index and centrality metrics as columns
    """
    degree_centrality = nx.degree_centrality(G)
    betweenness_centrality = nx.betweenness_centrality(G)
    clustering_coeff = nx.clustering(G)
    
    metrics = pd.DataFrame({
        'degree_centrality': pd.Series(degree_centrality),
        'betweenness_centrality': pd.Series(betweenness_centrality),
        'clustering_coefficient': pd.Series(clustering_coeff)
    })
    
    return metrics

def train_risk_predictor(df, G):
    """
    Trains a Random Forest classifier to predict if a country is 'High Risk'
    based on its graph metrics and basic features.
    
    Target: High Growth Rate (Top 33% percentile)
    Features: Degree, Betweenness, Clustering Coeff, Total Cases (normalized)
    """
    print("Calculating graph metrics...")
    graph_metrics = calculate_graph_metrics(G)
    
    # Merge graph metrics with original dataframe
    # Ensure 'country' is the key
    df_ml = df.set_index('country').join(graph_metrics, how='inner')
    
    # Define Target: High Growth Rate (Top 33%)
    # We want to see if network position predicts spread intensity
    threshold = df_ml['new_cases_smoothed_per_million'].quantile(0.67)
    df_ml['is_high_risk'] = (df_ml['new_cases_smoothed_per_million'] > threshold).astype(int)
    
    print(f"Risk Threshold (Growth Rate): > {threshold:.2f}")
    print(f"Class Balance: {df_ml['is_high_risk'].value_counts().to_dict()}")
    
    # Features
    feature_cols = ['degree_centrality', 'betweenness_centrality', 'clustering_coefficient', 'total_cases_per_million']
    X = df_ml[feature_cols]
    y = df_ml['is_high_risk']
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Train
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    # Evaluate
    y_pred = clf.predict(X_test)
    print("\n--- ML Model Evaluation (Risk Prediction) ---")
    print(classification_report(y_test, y_pred))
    
    # Feature Importance
    importances = pd.Series(clf.feature_importances_, index=feature_cols).sort_values(ascending=False)
    print("\nFeature Importance:")
    print(importances)
    
    return clf, importances
