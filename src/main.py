import sys
import os

# Add src to path to allow imports if running from root
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import load_data, filter_by_date, get_latest_date, get_latest_valid_date
from features import extract_features
from graph_builder import build_similarity_graph
from clustering import apply_kmeans, apply_community_detection
from visualizations import plot_network, plot_clusters
from ml_models import train_risk_predictor

def main():
    print("=== Graph-based Disease Dynamics ML ===")
    
    # 1. Load Data
    try:
        df = load_data()
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # 2. Select Date
    # We need these features to be present
    required_features = ['total_cases_per_million', 'total_deaths_per_million', 'new_cases_smoothed_per_million']
    
    print("Finding latest date with sufficient data...")
    target_date = get_latest_valid_date(df, required_features, min_countries=50)
    
    if target_date is None:
        print("Could not find any date with sufficient data for analysis.")
        return
        
    print(f"Analyzing data for: {target_date.date()}")
    
    df_day = filter_by_date(df, target_date)
    
    if df_day.empty:
        print("No data found for this date.")
        return
        
    print(f"Countries with data: {len(df_day)}")

    # 3. Extract Features
    print("\n--- Feature Extraction ---")
    try:
        df_clean, X_scaled = extract_features(df_day)
        print(f"Features extracted for {len(df_clean)} countries.")
    except ValueError as e:
        print(f"Error extracting features: {e}")
        return

    # 4. Clustering
    print("\n--- Clustering ---")
    n_clusters = 4
    print(f"Applying K-Means with {n_clusters} clusters...")
    df_clustered, labels = apply_kmeans(df_clean, X_scaled, n_clusters=n_clusters)
    print("Clustering complete.")
    
    # 5. Build Graph
    print("\n--- Graph Construction ---")
    k_neighbors = 5
    print(f"Building similarity graph (k={k_neighbors})...")
    G = build_similarity_graph(df_clustered, X_scaled, k=k_neighbors)
    print(f"Graph built: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges.")
    
    # 6. Community Detection
    print("\n--- Community Detection ---")
    community_map = apply_community_detection(G)
    num_communities = len(set(community_map.values()))
    print(f"Detected {num_communities} communities.")
    
    # 7. ML Risk Prediction
    print("\n--- Supervised Learning: Risk Prediction ---")
    # We use the graph structure to predict if a country has high spread growth
    train_risk_predictor(df_clustered, G)
    
    # 8. Visualization
    print("\n--- Visualization ---")
    print("Opening interactive plots...")
    
    # Plot clusters (Plotly - opens in browser)
    plot_clusters(df_clustered)
    
    # Plot network (Matplotlib - opens window)
    plot_network(G, community_map)
    
    print("\nAnalysis Complete.")

if __name__ == "__main__":
    main()
