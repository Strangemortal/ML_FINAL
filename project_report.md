# Graph-based Disease Dynamics Analysis and Simulation

## 1. Introduction
The spread of infectious diseases is a complex phenomenon influenced by biological parameters, human interaction patterns, and geographical factors. Traditional epidemiological models often treat populations as homogenous. This project integrates **Machine Learning (ML)** and **Graph Theory** to analyze global disease dynamics and provides an interactive **SEIR (Susceptible-Exposed-Infectious-Recovered)** simulation to visualize spread patterns in high-density regions like India.

## 2. Problem Statement
Understanding and predicting the trajectory of a pandemic requires more than just time-series analysis. Key challenges include:
*   Identifying clusters of countries with similar pandemic profiles.
*   Visualizing the underlying network of disease similarity between nations.
*   Simulating how population density and epidemiological parameters (like $R_0$) impact local spread in a spatial context.

## 3. Objectives
The primary objectives of this project are:
1.  **Global Analysis**: To classify countries into risk clusters based on infection and mortality rates using Unsupervised Learning.
2.  **Network Visualization**: To construct and visualize a similarity graph representing the "pandemic proximity" between countries.
3.  **Interactive Simulation**: To develop a web-based, interactive SEIR model that simulates disease spread on a spatial grid, incorporating real-world population density data for India.
4.  **User Interaction**: To allow users to dynamically adjust parameters (Transmission rate, Infectious period) and interact with the simulation (e.g., "Patient Zero" seeding).

## 4. Software Requirements
### Backend & Analysis
*   **Language**: Python 3.x
*   **Libraries**:
    *   `pandas`: Data manipulation and analysis.
    *   `scikit-learn`: Machine learning algorithms (K-Means, Normalization).
    *   `networkx`: Graph construction and centrality analysis.
    *   `matplotlib` / `plotly`: Static and interactive visualizations.

### Frontend & Simulation
*   **Languages**: HTML5, CSS3, JavaScript (ES6+)
*   **Technologies**:
    *   **HTML5 Canvas**: High-performance rendering for the spatial grid and network graphs.
    *   **Fetch API**: Asynchronous data loading (CSV parsing).
*   **Data Sources**:
    *   *Our World in Data* (COVID-19 Dataset).
    *   Population Density Grid Data (`density.csv`).

## 5. Methodology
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

## 6. Algorithms and Techniques Used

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

**Dynamics**:
$$ \frac{dS}{dt} = -\beta S I $$
$$ \frac{dE}{dt} = \beta S I - \sigma E $$
$$ \frac{dI}{dt} = \sigma E - \gamma I $$
$$ \frac{dR}{dt} = \gamma I $$

Where $\beta = R_0 \cdot \gamma$.

### D. Cellular Automata (Spatial Grid)
Used for the India-specific simulation. The domain is divided into a grid where each cell $(x, y)$ has a state and susceptibility based on population density ($Z$).
*   **Transition Rule**: A cell becomes Exposed based on the infection pressure from its 8 neighbors (Moore neighborhood) and its local density-derived susceptibility.

## 7. Conclusion
This project successfully demonstrates the power of combining data-driven ML analysis with mechanistic simulation models. The global analysis provides a macroscopic view of the pandemic's structure, identifying similar regions. The local SEIR simulation offers a microscopic view, highlighting how population density acts as a catalyst for spread. The interactive dashboard bridges the gap between complex mathematical models and intuitive user understanding.

## 8. References
1.  *Our World in Data* - COVID-19 Dataset. [https://github.com/owid/covid-19-data](https://github.com/owid/covid-19-data)
2.  Kermack, W. O., & McKendrick, A. G. (1927). *A contribution to the mathematical theory of epidemics*. Proceedings of the Royal Society of London.
3.  Newman, M. E. J. (2010). *Networks: An Introduction*. Oxford University Press.
4.  Scikit-learn Documentation. [https://scikit-learn.org/](https://scikit-learn.org/)
