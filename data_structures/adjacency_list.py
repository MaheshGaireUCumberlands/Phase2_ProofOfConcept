from collections import defaultdict
import heapq

class AdjacencyList:
    """
    Memory-efficient adjacency list with optional caching for top-N neighbors.
    """

    def __init__(self, top_n_cache=None):
        """
        top_n_cache: int or None. If set, caches top-N neighbors for each node.
        """
        self.adj_list = defaultdict(dict)  # {node: {neighbor: weight}}
        self.top_n_cache = top_n_cache
        self.cache = {}  # {node: [(neighbor, weight), ...]}

    def add_edge(self, node, neighbor, weight=1):
        """
        Add or update edge weight between node and neighbor.
        """
        self.adj_list[node][neighbor] = weight
        # Invalidate cache for the node
        if node in self.cache:
            del self.cache[node]

    def get_neighbors(self, node):
        """
        Retrieve neighbors of a node. Returns a dict {neighbor: weight}.
        """
        return self.adj_list.get(node, {})

    def get_top_n_neighbors(self, node):
        """
        Retrieve top-N neighbors based on weight. Uses caching if top_n_cache is set.
        """
        if self.top_n_cache is None:
            raise ValueError("top_n_cache not set for this adjacency list.")

        if node in self.cache:
            return self.cache[node]

        neighbors = self.adj_list.get(node, {})
        top_n = heapq.nlargest(self.top_n_cache, neighbors.items(), key=lambda x: x[1])
        self.cache[node] = top_n
        return top_n

    def remove_edge(self, node, neighbor):
        """
        Remove an edge. Also invalidates cache for the node.
        """
        if neighbor in self.adj_list.get(node, {}):
            del self.adj_list[node][neighbor]
            if node in self.cache:
                del self.cache[node]

    def __str__(self):
        return str(dict(self.adj_list))
