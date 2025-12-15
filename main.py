import networkx as nx
import matplotlib.pyplot as plt

class Graf:
    def __init__(self):
        self.graph = nx.Graph()

    def add_node(self, node):
        self.graph.add_node(node)
    
    def add_edge(self, u, v, weight=1):
        self.graph.add_edge(u, v, weight=weight)

    def visualize_graph(self):
        pos = nx.spring_layout(self.graph)
        weights = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw(self.graph, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10)
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=weights)
        plt.show()
    
    def shortest_path(self, start, end):
        path = nx.dijkstra_path(self.graph, start, end)
        print(f"Jalur terpendek dari {start} ke {end}: {path}")
        return path
    
    def visual_shortest_path(self, start, end):
        path = self.shortest_path(start, end)
        pos = nx.spring_layout(self.graph)
        weights = nx.get_edge_attributes(self.graph, 'weight')
        
        plt.figure()
        nx.draw(self.graph, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10)
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=weights)
        
        # Highlight the shortest path
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(self.graph, pos, edgelist=path_edges, edge_color='r', width=2)
        
        plt.show()
    
    def tentukan_derajat_simpul(self):
        """Tentukan derajat setiap simpul dalam graf"""
        print("Derajat setiap simpul:")
        for node in self.graph.nodes():
            degree = self.graph.degree(node)
            print(f"Simpul {node}: derajat {degree}")
        return dict(self.graph.degree())
    
    def cek_cycle(self):
        """Tentukan apakah graf memiliki cycle"""
        try:
            cycles = list(nx.simple_cycles(self.graph.to_directed()))
            if cycles or not nx.is_forest(self.graph):
                print("Graf memiliki cycle.")
                # Cari cycle menggunakan metode lain untuk undirected graph
                cycle_edges = []
                for edge in self.graph.edges():
                    temp_graph = self.graph.copy()
                    temp_graph.remove_edge(*edge)
                    if nx.has_path(temp_graph, edge[0], edge[1]):
                        cycle_edges.append(edge)
                if cycle_edges:
                    print(f"Contoh edge yang membentuk cycle: {cycle_edges[0]}")
                return True
            else:
                print("Graf tidak memiliki cycle (Graf adalah tree/forest).")
                return False
        except:
            # Alternatif: cek apakah graf adalah tree
            if nx.is_connected(self.graph):
                if self.graph.number_of_edges() == self.graph.number_of_nodes() - 1:
                    print("Graf tidak memiliki cycle (Graf adalah tree).")
                    return False
                else:
                    print("Graf memiliki cycle.")
                    return True
            else:
                if nx.is_forest(self.graph):
                    print("Graf tidak memiliki cycle (Graf adalah forest).")
                    return False
                else:
                    print("Graf memiliki cycle.")
                    return True
    
    def cek_connected(self):
        """Tentukan apakah graf connected"""
        is_connected = nx.is_connected(self.graph)
        if is_connected:
            print("Graf ini adalah connected.")
            print("Penjelasan: Semua simpul dapat dijangkau dari simpul manapun.")
        else:
            print("Graf ini tidak connected.")
            num_components = nx.number_connected_components(self.graph)
            components = list(nx.connected_components(self.graph))
            print(f"Penjelasan: Graf memiliki {num_components} komponen terpisah:")
            for i, component in enumerate(components, 1):
                print(f"  Komponen {i}: {component}")
        return is_connected
    
    def bfs_traversal(self, start):
        """Breadth-First Search (BFS) dari simpul awal"""
        visited = []
        queue = [start]
        visited_set = set()
        
        while queue:
            node = queue.pop(0)
            if node not in visited_set:
                visited.append(node)
                visited_set.add(node)
                # Dapatkan tetangga dan urutkan berdasarkan alfabet
                neighbors = sorted(self.graph.neighbors(node))
                for neighbor in neighbors:
                    if neighbor not in visited_set:
                        queue.append(neighbor)
        
        print(f"Urutan kunjungan BFS dari simpul {start}: {visited}")
        return visited
    
    def dfs_traversal(self, start):
        """Depth-First Search (DFS) rekursif dari simpul awal"""
        visited = []
        visited_set = set()
        
        def dfs_recursive(node):
            if node not in visited_set:
                visited.append(node)
                visited_set.add(node)
                # Dapatkan tetangga dan urutkan berdasarkan alfabet
                neighbors = sorted(self.graph.neighbors(node))
                for neighbor in neighbors:
                    dfs_recursive(neighbor)
        
        dfs_recursive(start)
        print(f"Urutan kunjungan DFS (rekursif) dari simpul {start}: {visited}")
        return visited
    
    def dijkstra_semua_simpul(self, start):
        """Algoritma Dijkstra untuk menentukan jarak minimum dari simpul awal ke semua simpul"""
        lengths = nx.single_source_dijkstra_path_length(self.graph, start, weight='weight')
        
        print(f"\nJarak minimum dari simpul {start} ke semua simpul:")
        for node in sorted(lengths.keys()):
            print(f"  {start} -> {node}: {lengths[node]:.1f}")
        
        return lengths
    
    def dijkstra_jalur_terpendek(self, start, end):
        """Algoritma Dijkstra untuk menentukan jalur terpendek dari start ke end"""
        path = nx.dijkstra_path(self.graph, start, end, weight='weight')
        length = nx.dijkstra_path_length(self.graph, start, end, weight='weight')
        
        print(f"\nJalur terpendek dari {start} ke {end}:")
        print(f"  Jalur: {' -> '.join(map(str, path))}")
        print(f"  Jarak total: {length:.1f}")
        
        return path, length
        

graph = Graf()

graph.add_node(1)
graph.add_node(2)
graph.add_node(3)
graph.add_node(4)
graph.add_node(5)

graph.add_edge(1, 2, weight=4.5)
graph.add_edge(1, 3, weight=3.2)
graph.add_edge(2, 4, weight=2.7)
graph.add_edge(3, 4, weight=1.8)
graph.add_edge(1, 4, weight=6.7)
graph.add_edge(3, 5, weight=2.7)

graph.visualize_graph()

# Jalur terpendek
graph.shortest_path(1, 5)
# [1, 3, 5]

# Visualisasi Jalur terpendek
graph.visual_shortest_path(1, 5)

graph.tentukan_derajat_simpul()
graph.cek_cycle()
graph.cek_connected()
graph.bfs_traversal(1)
graph.dfs_traversal(1)
graph.dijkstra_semua_simpul(1)
graph.dijkstra_jalur_terpendek(1, 5)