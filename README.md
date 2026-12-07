# GraphXLib

A lightweight, dependency-free Python library for core data structures and graph algorithms, built from scratch. 

Designed with a focus on mathematical rigor, clean abstraction, and algorithmic efficiency. 

## Features

- **Data Structures**: Linked Lists, Stacks, Queues, Hash Tables, Trees (BST, AVL).
- **Graph Algorithms**: 
  - **Traversals**: BFS, DFS
  - **Shortest Path**: Dijkstra, Bellman-Ford (with negative cycle detection), Floyd-Warshall
  - **Minimum Spanning Tree**: Kruskal (with Union-Find), Prim
  - **Topological Sort**: Kahn's algorithm
- **Utilities**: Union-Find (Disjoint Set) with path compression, Huffman Coding.

## Installation

You can install the package directly from the source code using `pip`:

```bash
git clone https://github.com/sokach112/graphxlib.git
cd graphxlib
pip install -e .
```

## Quick Start

### 1. Graph Algorithms (Shortest Path)

```python
from graphxlib.graph import WeightedGraph

# Initialize graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}

# Run Dijkstra
distance, path = WeightedGraph.dijkstra(graph, 'A', 'D')
print(f"Shortest Distance: {distance}")  # Output: 5
print(f"Path: {path}")                   # Output: A -> B -> C -> D
```

### 2. Minimum Spanning Tree (Kruskal)

```python
from graphxlib.graph import WeightedGraph

edges = [
    ('A', 'B', 1),
    ('A', 'C', 4),
    ('B', 'C', 2),
    ('B', 'D', 5),
    ('C', 'D', 1)
]

mst_weight, mst_edges = WeightedGraph.kruskal(edges, num_nodes=4)
print(f"MST Total Weight: {mst_weight}") 
# Output: 4 (Edges: A-B, C-D, B-C)
```

### 3. Tree Structures (AVL Tree)

```python
from graphxlib.tree import AVLTreeNode

root = None
for val in [10, 20, 30, 40, 50, 25]:
    root = AVLTreeNode.insert(root, val)

# The tree automatically balances itself via rotations
```

## Architectural Design

- **Zero Dependencies**: No external libraries required (e.g., `numpy`, `networkx`). Pure Python standard library.
- **State Compression**: For graph traversals (like finding keys in a maze), state compression (Bitmask) is utilized to reduce memory footprint.
- **Iterative vs. Recursive**: Core traversals offer both recursive elegance and iterative robustness (explicit stack/queue) to avoid `RecursionError` on massive datasets.

## Testing

To run the built-in test suites:

```bash
python -m unittest discover tests
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Limitless** (2026, from NJUAI)