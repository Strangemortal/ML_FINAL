# Graph-based Disease Dynamics ML

**A graph-based machine learning system to visualize and analyze how a contagious disease (e.g. COVID-19) spreads between countries or locations, using network graphs and clustering.**

![Dashboard Screenshot](assets/1.png)

## 1. Introduction
The spread of infectious diseases is a complex phenomenon influenced by biological parameters, human interaction patterns, and geographical factors. Traditional epidemiological models often treat populations as homogenous. This project integrates **Machine Learning (ML)** and **Graph Theory** to analyze global disease dynamics and provides an interactive **SEIR (Susceptible-Exposed-Infectious-Recovered)** simulation to visualize spread patterns in high-density regions like India.

## 2. Features

- **Network Visualization:** Each country/node sized by case count, edges represent similarity/connection.
- **K-Means Clustering:** Clusters countries by cases per million, deaths per million, and growth rate.
- **Community Detection:** Reveals high-risk groups using graph algorithms.
- **Interactive Analysis:** Select date, cluster count, and number of countries to analyze and visualize spread over time.
- **Color-Coded Risk Levels:** Red = highest risk, green = lowest risk.
- **Statistics Display:** Node/edge count, cluster stats, feature averages.
- **Live Simulation:** Interactive SEIR model on a spatial grid to simulate disease spread.

## 3. Methodology
The project follows a structured pipeline:

1.  **Data Ingestion**: Loading global COVID-19 data (`compact.csv`) and spatial density data (`density.csv`).
2.  **Preprocessing**:
    *   Filtering data for specific dates and countries.
    *   Normalizing features (Cases per million, Deaths per million, Growth rate) to a 0-1 scale.
3.  **Machine Learning Analysis**:
    *   Applying **K-Means Clustering** to group countries with similar pandemic trajectories.
    *   Building a **k-Nearest Neighbors (k-NN)** graph where nodes are countries and edges represent similarity.
4.  **Simulation Engine**:
    *   Implementing a **Spatial SEIR Model** using Cellular Automata.
    *   Mapping real-world density data to grid cell susceptibility.
    *   Solving discrete-time difference equations for state transitions (S $\to$ E $\to$ I $\to$ R).

## 4. Algorithms and Techniques Used

### A. K-Means Clustering
Used to categorize countries into distinct risk groups (e.g., "High Cases/Low Growth", "Emerging Outbreak").
*   **Input**: Normalized feature vectors ($x_i$).
*   **Process**: Iteratively minimizes within-cluster variance.
*   **Output**: Cluster labels for each country.

### B. Graph Construction (Similarity Network)
Constructs a graph $G(V, E)$ where $V$ is the set of countries.
*   **Edge Creation**: An edge $(u, v)$ exists if country $v$ is among the $k$ nearest neighbors of $u$ in the feature space (Euclidean distance).
*   **Weighting**: Edges are weighted by similarity: $w_{uv} = \frac{1}{1 + d(u, v)}$.

### C. SEIR Compartmental Model
The simulation models the flow of individuals between four states:
*   **Susceptible ($S$)**: Healthy individuals.
*   **Exposed ($E$)**: Infected but not yet infectious (Latent period $\sigma^{-1}$).
*   **Infectious ($I$)**: Can transmit the disease (Infectious period $\gamma^{-1}$).
*   **Recovered ($R$)**: Immune or removed.

### D. Cellular Automata (Spatial Grid)
Used for the India-specific simulation. The domain is divided into a grid where each cell $(x, y)$ has a state and susceptibility based on population density ($Z$).
*   **Transition Rule**: A cell becomes Exposed based on the infection pressure from its 8 neighbors (Moore neighborhood) and its local density-derived susceptibility.

## 5. Screenshots

### Dashboard
The main dashboard visualizes the network graph of countries and their risk clusters.
![Dashboard](assets/1.png)

### Simulation
The simulation page shows the spread of the disease over time on a spatial grid.
![Simulation](assets/2.png)
![Simulation](assets/3.png)

## 6. Getting Started

### Prerequisites

- Python 3.8+
- Pip
- Recommended: virtualenv

### Key Packages

- pandas
- numpy
- scikit-learn
- networkx
- matplotlib
- plotly

### Folder Structure

```
disease-spread-network-analyzer/
|-- assets/
|   |-- dashboard_screenshot.png         # Screenshot of dashboard
|   |-- simulation_screenshot.png        # Screenshot of simulation
|-- data/
|   |-- compact.csv                      # Raw COVID dataset
|-- notebooks/
|   |-- analysis.ipynb                   # EDA and model experiments
|-- src/
|   |-- data_loader.py                   # Fetch and load data
|   |-- features.py                      # Feature engineering
|   |-- graph_builder.py                 # Graph construction
|   |-- clustering.py                    # K-Means & community detection
|   |-- visualizations.py                # Network/scatter plots
|   |-- main.py                          # Main script for analysis & UI
|-- README.md
|-- requirements.txt
|-- server.py                            # Web server for dashboard
|-- dashboard.html                       # Dashboard UI
|-- simulation.html                      # Simulation UI
```

### Quick Start

```bash
git clone https://github.com/your-username/disease-spread-network-analyzer.git
cd disease-spread-network-analyzer
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
# Download compact.csv into ./data if not present
python server.py
```

Then open `http://localhost:8000/dashboard.html` in your browser.

## 7. License

MIT License (see LICENSE)

## 8. Author

Your Name – [bittu979766@gmail.com]
