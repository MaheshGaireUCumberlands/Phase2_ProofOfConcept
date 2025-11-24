class AdjacencyList:
    def __init__(self):
        self.adj = {}

    def add_edge(self, node, neighbor):
        if node not in self.adj:
            self.adj[node] = []
        self.adj[node].append(neighbor)

    def get_neighbors(self, node):
        return self.adj.get(node, [])

    def display(self):
        for node, neighbors in self.adj.items():
            print(f"{node}: {neighbors}")