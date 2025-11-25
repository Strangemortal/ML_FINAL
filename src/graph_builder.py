import networkx as nx
from sklearn.metrics.pairwise import euclidean_distances
import numpy as np

def build_similarity_graph(df, X_scaled, k=5):
    """
    Builds a graph where nodes are countries and edges represent similarity.
    Edges are drawn between each node and its k-nearest neighbors in feature space.
    
    Args:
        df: DataFrame containing country names and total_cases (for node size)
        X_scaled: Scaled feature matrix
        k: Number of nearest neighbors to connect
        
    Returns:
        G: NetworkX Graph
    """
    countries = df['country'].tolist()
    # Fill NaNs in total_cases with 0 for node sizing
    cases = df['total_cases'].fillna(0).tolist()
    
    G = nx.Graph()
    
    # Add nodes with attributes
    for i, country in enumerate(countries):
        # Use log scale for size to avoid huge disparities, or just raw value
        # Let's store raw value, visualization can handle scaling
        G.add_node(country, size=cases[i], label=country)
        
    # Calculate distances
    # euclidean_distances returns a matrix where [i][j] is dist between i and j
    dists = euclidean_distances(X_scaled)
    
    # Add edges
    for i in range(len(countries)):
        # Get indices of k nearest neighbors (excluding self)
        # argsort returns indices that would sort the array (ascending distance)
        # We take [1:k+1] because index 0 is the node itself (distance 0)
        nearest_indices = np.argsort(dists[i])[1:k+1]
        
        for j in nearest_indices:
            # Weight can be inverse of distance (similarity)
            # Add small epsilon to avoid division by zero if dist is 0
            weight = 1.0 / (1.0 + dists[i][j])
            
            # Add edge if not exists (Graph is undirected, so order doesn't matter)
            G.add_edge(countries[i], countries[j], weight=weight)
            
    return G
