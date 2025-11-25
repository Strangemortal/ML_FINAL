from sklearn.cluster import KMeans
import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities

def apply_kmeans(df, X_scaled, n_clusters=5):
    """
    Applies K-Means clustering to the feature matrix.
    
    Args:
        df: DataFrame to append cluster labels to
        X_scaled: Feature matrix
        n_clusters: Number of clusters
        
    Returns:
        df: DataFrame with new 'cluster' column
        labels: Cluster labels
    """
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    df['cluster'] = labels
    return df, labels

def apply_community_detection(G):
    """
    Applies community detection on the graph using Greedy Modularity.
    
    Args:
        G: NetworkX Graph
        
    Returns:
        community_map: Dictionary mapping country name to community ID
    """
    # greedy_modularity_communities returns list of sets of nodes (frozensets)
    communities = list(greedy_modularity_communities(G))
    
    # Create a mapping country -> community_id
    community_map = {}
    for i, comm in enumerate(communities):
        for country in comm:
            community_map[country] = i
            
    return community_map
