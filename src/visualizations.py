import matplotlib.pyplot as plt
import networkx as nx
import plotly.express as px
import pandas as pd
import numpy as np

def plot_network(G, community_map=None):
    """Plots the network graph using Matplotlib."""
    print("Generating network plot...")
    # Use spring layout for force-directed graph
    pos = nx.spring_layout(G, k=0.2, iterations=50, seed=42)
    
    plt.figure(figsize=(14, 10))
    
    # Node colors based on community
    if community_map:
        # Ensure order matches G.nodes()
        # Map community IDs to colors
        communities = [community_map.get(node, 0) for node in G.nodes()]
        node_colors = communities
    else:
        node_colors = 'skyblue'
        
    # Node sizes based on 'size' attribute (scaled)
    # 'size' is total_cases. Scale it down.
    raw_sizes = np.array([G.nodes[node].get('size', 100) for node in G.nodes()])
    # Log scale for better visualization of large disparities
    # Add 1 to avoid log(0)
    node_sizes = np.log1p(raw_sizes) * 50
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, cmap=plt.cm.tab20, alpha=0.8)
    
    # Draw edges
    nx.draw_networkx_edges(G, pos, alpha=0.2, edge_color='gray')
    
    # Draw labels (only for larger nodes to avoid clutter)
    # Calculate threshold for labeling
    if len(node_sizes) > 0:
        size_threshold = np.percentile(node_sizes, 80) # Label top 20%
        labels = {node: node for node, size in zip(G.nodes(), node_sizes) if size > size_threshold}
        nx.draw_networkx_labels(G, pos, labels=labels, font_size=8, font_weight='bold')
    
    plt.title("Disease Spread Network (Similarity Graph)\nNodes colored by Community, Sized by Total Cases")
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def plot_clusters(df):
    """Plots clusters using Plotly."""
    print("Generating cluster scatter plot...")
    # Ensure cluster column is categorical for discrete colors
    df['cluster'] = df['cluster'].astype(str)
    
    fig = px.scatter(
        df, 
        x='total_cases_per_million', 
        y='total_deaths_per_million', 
        size='new_cases_smoothed_per_million',
        color='cluster',
        hover_name='country',
        log_x=True, 
        log_y=True,
        title="COVID-19 Risk Clusters (Log Scale)",
        labels={
            'total_cases_per_million': 'Total Cases per Million',
            'total_deaths_per_million': 'Total Deaths per Million',
            'new_cases_smoothed_per_million': 'Growth Rate (New Cases/Million)',
            'cluster': 'Risk Cluster'
        }
    )
    fig.show()
