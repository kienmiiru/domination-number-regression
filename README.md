# Rediscovering Domination Number Formulas for Graph Families via Symbolic Regression

This repository contains the code and datasets used to investigate the use of symbolic regression in rediscovering closed-form formulas for the domination number, $\gamma(G)$, of specific graph families. This project demonstrates how machine learning techniques can be applied to graph theory to automatically discover mathematical formulas.

## About the Domination Number

In graph theory, a **dominating set** of a graph $G$ is a subset $D$ of vertices such that every vertex not in $D$ is adjacent to at least one vertex in $D$. The **domination number** $\gamma(G)$ is the size of the smallest dominating set. Domination numbers have practical applications in facility location, sensor network placement, and other optimization problems.

## Graph Families Studied

This project applies symbolic regression to rediscover domination number formulas for 11 different graph families:

1. **C_n**: Cycle graphs with $n$ vertices
2. **P_n**: Path graphs with $n$ vertices
3. **K_n**: Complete graphs with $n$ vertices
4. **K_{m,n}**: Complete bipartite graphs
5. **G(n)**: Generalized Petersen graphs
6. **P_m ▷ K_n**
7. **S_m ▷ K_n**
8. **C_n ◇ H**
9. **T_n(m)**
10. **C_n(m)**
11. **A_n**: Antiprism graphs

## Project Structure

```
├── 1. C_n.py through 11. A_n.py      # Scripts to run symbolic regression on each graph family
├── generate_dataset.py                # Generates CSV datasets with graphs and computed domination numbers
├── sr.py                              # Symbolic regression utilities and model configuration
├── dataset/                           # Generated datasets (CSV files with graph data and domination numbers)
├── graphs/                            # Exported graph visualizations
└── result/                            # Symbolic regression results organized by graph family
    ├── C_n/
    ├── P_n/
    ├── K_n/
    └── ... (results for other graph families)
```

## Setup and Installation

### Requirements

- Python 3.8+
- pandas
- numpy
- PySR (Python Symbolic Regression)
- tqdm (for progress bars)

### Installation

```bash
# Clone the repository
git clone https://github.com/kienmiiru/domination-number-regression
cd domination-number-regression

# Install dependencies
pip install pandas numpy pysr tqdm
```
For PySR, you may need to follow additional installation instructions based on your operating system, as it relies on Julia for symbolic regression. Alternatively, you can use the docker image provided in the [repository](https://github.com/MilesCranmer/PySR) for a pre-configured environment.

## Usage

### Generating Datasets

To generate or regenerate the datasets with computed domination numbers:

```bash
python generate_dataset.py
```

This will process graph data and compute the domination number for each graph using brute-force search over all possible subsets.

### Running Symbolic Regression

To run symbolic regression on a specific graph family:

```bash
python "1. C_n.py"           # For cycle graphs
python "2. P_n.py"           # For path graphs
python "3. K_n.py"           # For complete graphs
# ... etc for other graph families
```

Each script will:
1. Load the corresponding dataset
2. Run PySR to find a symbolic formula
3. Output the discovered equation(s)
4. Save results to the `result/` directory

### Configuration

The symbolic regression parameters are defined in `sr.py`:

- **Operators**: `floor`, `ceil`, `+`, `-`, `*`, `/`
- **Loss function**: L1 (absolute error)
- **Iterations**: 100
- **Population size**: 100 per generation
- **Max equation complexity**: 25
- **Random state**: 67 (for reproducibility)

## Results

Discovered formulas are saved in `result/<GraphFamily>/` directories. Each result includes:

- **hall_of_fame.csv**: A ranked list of discovered equations by complexity and loss
- **Checkpoint files**: For resuming interrupted runs

### Example Results

For cycle graphs C_n, the symbolic regression discovered: $\gamma(C_n) = \lceil n/3 \rceil$

This matches the known theoretical result, demonstrating the effectiveness of the approach.
