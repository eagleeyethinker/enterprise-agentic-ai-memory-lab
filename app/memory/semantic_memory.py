
import networkx as nx

class SemanticMemory:
    def __init__(self):
        self.graph = nx.Graph()
        self.graph.add_edge("Employee", "Manager")
        self.graph.add_edge("Manager", "Director")
        self.graph.add_edge("Policy", "Compliance")

    def relationships(self, node):
        return list(self.graph.neighbors(node))
