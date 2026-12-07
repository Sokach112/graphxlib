"""
This is a toolbox for graph algorithms. Here graphs are stored by adjacency lists.

Unweighted graph adjacency entry: "start: [end]"
Weighted graph adjacency entry: "start: [(end, weight)]"

Main algorithms are included.
"""


from typing import List, Dict, Tuple, Set, Callable, Any, Optional
from collections import deque
import heapq, traceback


class NegativeCycleError(Exception):
    pass


class UnionFind:
    def __init__(self):
        self.parent: Dict[Any, Any] = {}

    def find(self, x):
        if x not in self.parent:
            self.parent[x] = x
            return x

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return False

        self.parent[rootX] = rootY
        return True


class Helper:
    """The class that contains helper functions."""
    @staticmethod
    def reconstruct_path(target, 
                         parents: Dict[Any, List], 
                         cycle_detect: bool = False, 
                         negatives: Optional[List[Any]] = None) -> str:
        curr = target
        negatives = negatives if negatives else []
        path = []
        while curr is not None:
            path.append(curr)
            curr = parents[curr]
            if cycle_detect and curr in negatives:
                raise NegativeCycleError("Negative cycle detected.")

        return ' -> '.join(map(str, path[::-1]))


    @staticmethod
    def bfs_search(graph: Dict[Any, List], start: Any) -> Tuple[Dict, Dict]:
        visited = set()
        parents = {start: None}
        q = deque([start])
        distances = {start: 0}

        while q:
            curr = q.popleft()
            visited.add(curr)

            for neighbor in graph[curr]:
                if neighbor not in visited:
                    distances[neighbor] = distances[curr] + 1
                    parents[neighbor] = curr
                    q.append(neighbor)

        return distances, parents


    @staticmethod
    def dijkstra_search(graph: Dict, start: Any) -> Tuple[Dict, Dict]:
        pq = [(0, start)]
        heapq.heapify(pq)
        distances = {node: float('inf') for node in graph}
        parents = {start: None}
        distances[start] = 0

        while pq:
            dist, curr = heapq.heappop(pq)
            if dist > distances[curr]:
                continue

            for neighbor, weight in graph[curr]:
                if dist + weight < distances[neighbor]:
                    heapq.heappush(pq, (dist + weight, neighbor))
                    distances[neighbor] = dist + weight
                    parents[neighbor] = curr

        return distances, parents


    @staticmethod
    def bellman_ford_search(graph: Dict, start: Any) -> Tuple[Dict, Dict, Set]:
        distances = {node: float('inf') for node in graph}
        distances[start] = 0
        parents = {start: None}
    
        for _ in range(len(graph) - 1):
            for u, edges in graph.items():
                if distances[u] != float('inf'):
                    for v, w in edges:
                        if distances[u] + w < distances[v]:
                            distances[v] = distances[u] + w
                            parents[v] = u
    
        negatives = set()
        for u, edges in graph.items():
            if distances[u] != float('inf'):
                for v, w in edges:
                    if distances[u] + w < distances[v]:
                        negatives.add(v)
    
        return distances, parents, negatives


class UnweightedGraph:
    @staticmethod
    def bfs(graph: Dict[Any, List], start: Any, target: Any) -> Tuple[int, str]:
        """
        BFS algorithm finds the shortest path on unweighted graphs.

        :params:
        graph: An adjacency list of an unweighted graph.
        start: The starting node.
        target: The destination.

        :return:
        A tuple contains the distance, and the path expressed in string.
        """

        if start not in graph or target not in graph:
            raise ValueError("Nodes doesn't exist.")

        distances, parents = Helper.bfs_search(graph, start)
        distance = distances.get(target, -1)

        if distance == -1:
            return -1, "Unreachable."

        path = Helper.reconstruct_path(target, parents)
        return distance, path


    @staticmethod
    def find_all_paths(graph: Dict[Any, List], start: Any, target: Any) -> List[List[Any]]:
        """
        DFS algorithm finds all paths on unweighted graphs.

        :params:
        graph: An adjacency list of an unweighted graph.
        start: The starting node.
        target: The destination.

        :return:
        A list contains all the paths.
        """

        res = []
        path = []

        def dfs(curr):
            path.append(curr)
            if curr == target:
                res.append(path.copy())
            else:
                for neighbor in graph.get(curr, []):
                    if neighbor not in path:
                        dfs(neighbor)
            path.pop()

        dfs(start)
        return res


    @staticmethod
    def topological_sort(graph: Dict[Any, List]) -> Dict[Any, int]:
        """
        Topological sort.

        :params:
        graph: An adjacency list of an unweighted DAG.
        start: The starting node.
        target: The destination.

        :return:
        A dictionary which maps nodes to their levels.
        """

        # Calculate in-degree
        in_deg = {node: 0 for node in graph}
        for node in graph:
            for neighbor in graph[node]:
                in_deg[neighbor] += 1

        # Find root
        q = deque([])
        for node in in_deg:
            if in_deg[node] == 0:
                q.append(node)
        if not q:
            raise ValueError("Cyclic graph.")

        # Sort
        hierarchy = {root: 0 for root in q}

        while q:
            curr = q.popleft()
            for neighbor in graph[curr]:
                in_deg[neighbor] -= 1
                if in_deg[neighbor] == 0:
                    q.append(neighbor)
                    hierarchy[neighbor] = hierarchy[curr] + 1

        if len(hierarchy) < len(graph):
            raise ValueError("Cyclic graph.")

        return hierarchy


class WeightedGraph:
    @staticmethod
    def dijkstra(graph: Dict[Any, List[Tuple[Any, int | float]]], 
                 start: Any, 
                 target: Any) -> Tuple[int | float, str]:
        """
        Dijkstra algorithm finds the shortest path on weighted graphs. 
        NON-NEGATIVELY weighted graphs only.

        :params:
        graph: An adjacency list of a weighted graph.
        start: The starting node.
        target: The destination.

        :return:
        A tuple contains the distance, and the path expressed in string.
        """

        if start not in graph or target not in graph:
            raise ValueError("Nodes doesn't exist.")

        distances, parents = Helper.dijkstra_search(graph, start)
        distance = distances[target]
        if distance == float('inf'):
            return float('inf'), "Unreachable."

        path = Helper.reconstruct_path(target, parents)
        return distance, path


    @staticmethod
    def bellman_ford(graph: Dict[Any, List[Tuple[Any, int | float]]], 
                     start: Any, 
                     target: Any) -> Tuple[int | float, str]:
        """
        Bellman-Ford algorithm. Graphs with negatively weighted edges allowed.
        Negative cycle detection enabled.
        
        :params:
        graph: An adjacency list of a weighted graph.
        start: The starting node.
        target: The destination.
        
        :return:
        A tuple contains the distance, and the path expressed in string.
        """
        
        if start not in graph or target not in graph:
            return float('inf'), "Nodes not found."
    
        distances, parents, negatives = Helper.bellman_ford_search(graph, start)
        distance = distances[target]
    
        if distance == float('inf'):
            return float('inf'), "Unreachable."
    
        try:
            path = Helper.reconstruct_path(target, parents, True, negatives)  # type: ignore
        except NegativeCycleError:
            return float('-inf'), "Negative cycle detected."
    
        return distance, path


    @staticmethod
    def floyd_warshall(graph: Dict[Any, List[Tuple[Any, int | float]]]) -> Dict[Any, Dict[Any, int | float]]:
        """
        Floyd-Warshall algorithm finds the shortest paths between nodes of a weighted graph.

        :params:
        graph: An adjacency list of a weighted graph.
        
        :return:
        A nested dictionary which shows the distances between every pair of nodes.
        """

        distances = {v: {node: float('inf') for node in graph} for v in graph}
        for node in graph:
            distances[node][node] = 0

        for u, edges in graph.items():
            for v, w in edges:
                distances[u][v] = w

        for k in graph:
            for i in graph:
                for j in graph:
                    if distances[i][k] == float('inf') or distances[k][j] == float('inf'):
                        continue
                    if distances[i][k] + distances[k][j] < distances[i][j]:
                        distances[i][j] = distances[i][k] + distances[k][j]

        return distances


    @staticmethod
    def kruskal(edges: List[Tuple[Any, Any, int | float]],
                num_nodes: int) -> Tuple[int | float, List[Tuple[Any, Any, int | float]]]:
        """
        Kruskal algorithm finds the MST (Minimum Spanning Tree) on weighted UNDIRECTED graphs.

        :params:
        edges: The list of all edges with their weights.
        
        :return:
        A tuple contains the total weight and the edges of the tree.
        """

        edges.sort(key=lambda x: x[2])

        uf = UnionFind()
        mst_weight = 0
        mst_edges = []

        for u, v, w in edges:
            if uf.union(u, v):
                mst_weight += w
                mst_edges.append((u, v, w))
                if len(mst_edges) == num_nodes - 1:
                    break

        if len(mst_edges) < num_nodes - 1:
            print("Warning: Graph is disconnected.")

        return mst_weight, mst_edges


    @staticmethod
    def prim(graph: Dict[Any, List[Tuple[Any, int | float]]]
             ) -> Tuple[int | float, List[Tuple[Any, Any, int | float]]]:
        """
        Prim algorithm finds the MST (Minimum Spanning Tree) on weighted UNDIRECTED graphs.
        
        :params:
        graph: An adjacency list of a weighted graph.
        
        :return:
        A tuple contains the total weight and the edges of the tree.
        """
        
        if not graph:
            return -1, []

        start = next(iter(graph))
        pq = [(w, start, v) for v, w in graph[start]]
        visited = set([start])
        heapq.heapify(pq)
        mst_weight = 0
        mst_edges = []

        while pq and len(visited) < len(graph):
            w, u, v = heapq.heappop(pq)
            if v in visited:
                continue

            visited.add(v)
            mst_weight += w
            mst_edges.append((u, v, w))

            for neighbor, w in graph[v]:
                if neighbor not in visited:
                    heapq.heappush(pq, (w, v, neighbor))

            if len(mst_edges) < len(graph) - 1:
                print("Warning: Graph is disconnected.")

        return mst_weight, mst_edges


class Test:
    def __init__(self, 
                 graph: Optional[Dict[Any, List]] = None, 
                 edges: Optional[List[Tuple[Any, Any, int | float]]] = None, 
                 nodes_num: int = 0,
                 start: Any = None, 
                 target: Any = None, 
                 function: Optional[Callable] = None):
        self.graph = graph if graph is not None else {}
        self.edges = edges if edges is not None else []
        self.nodes_num = nodes_num
        self.start = start
        self.target = target
        self.function = function


def run_tests(tests: List[Test]):
    print("======= Tests started! =======")
    FIND_GLOBAL: List[Callable[[Dict, Any], Tuple[Dict, Dict]]] = [
        Helper.bfs_search, 
        Helper.dijkstra_search, 
        Helper.bellman_ford_search  # type: ignore
    ]

    FIND_PATHS: List[Callable[[Dict, Any, Any], Tuple[int | float, str]]] = [
        UnweightedGraph.bfs, 
        WeightedGraph.dijkstra, 
        WeightedGraph.bellman_ford
    ]

    for i, test in enumerate(tests):
        print(f"=== Test #{i + 1} ===")
        try:
            if test.function in FIND_GLOBAL:
                distances, _, *_ = test.function(test.graph, test.start)  # type: ignore
                print(f"Distances: {distances}")

            elif test.function in FIND_PATHS:
                distance, path = test.function(test.graph, test.start, test.target)  # type: ignore
                print(f"Distance: {distance}; Path: {path}")

            elif test.function is UnweightedGraph.find_all_paths:
                all_paths = UnweightedGraph.find_all_paths(test.graph, test.start, test.target)
                print(f"All paths: {all_paths}")

            elif test.function is UnweightedGraph.topological_sort:
                hierarchy = UnweightedGraph.topological_sort(test.graph)
                print(f"Hierarchy: {hierarchy}")

            elif test.function is WeightedGraph.floyd_warshall:
                res = WeightedGraph.floyd_warshall(test.graph)
                print(f"All distances: {res}")

            elif test.function == WeightedGraph.kruskal:
                mst_w, mst_e = WeightedGraph.kruskal(test.edges, test.nodes_num)
                print(f"MST weight: {mst_w}; MST edges: {mst_e}")

            else:
                print("Function not to be tested.")

            print("\n")

        except Exception as e:
            print(f"Test #{i} Failed: {repr(e)}")
            traceback.print_exc()
            print("\n")
            continue

    print("======= All tests completed! =======")


if __name__ == '__main__':
    graph_1 = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5)],
        'C': [('D', 1)],
        'D': []
    }
    
    graph_2 = {
        'S': [('A', 10), ('B', 1)],
        'A': [('T', 1)],
        'B': [('T', 100)],
        'T': []
    }
    
    graph_3 = {
        'A': [('D', 4), ('B', 1)],
        'B': [('A', 1), ('C', 2)],
        'C': [('B', 2), ('D', 3)],
        'D': [('C', 3), ('A', 4)]
    }

    graph_4 = {
        'S': [('A', 4), ('B', 5)],
        'A': [('C', -3)],
        'B': [('C', 2)],
        'C': [('D', 4)],
        'D': [('E', -2)],
        'E': []
    }

    graph_5 = {
        'A': [('B', 1)],
        'B': [('C', -2)],
        'C': [('A', -1)]
    }

    edges_6 = [
        ('A', 'B', 1),
        ('A', 'C', 4),
        ('B', 'C', 2),
        ('B', 'D', 5),
        ('C', 'D', 1)
    ]

    tests = [
        Test(graph=graph_1, start='A', function=Helper.dijkstra_search), 
        Test(graph=graph_2, start='A', function=Helper.dijkstra_search),
        Test(graph=graph_3, start='A', target='C', function=WeightedGraph.dijkstra),
        Test(graph=graph_4, start='A', function=Helper.bellman_ford_search), 
        Test(graph=graph_5, start='A', target='C', function=WeightedGraph.bellman_ford), 
        Test(edges=edges_6, nodes_num=4,   # type: ignore
             function=WeightedGraph.kruskal) 
    ]

    run_tests(tests)
