from main import Graf

# Soal 3 — BFS, DFS, dan Dijkstra
print("="*70)
print("SOAL 3 — BFS, DFS, DAN DIJKSTRA")
print("="*70)

# Membuat graf
graph = Graf()

# Menambahkan simpul (vertices)
vertices = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
for v in vertices:
    graph.add_node(v)

# Menambahkan sisi (edges) dengan bobot
edges = [
    ('A', 'B', 2),
    ('A', 'C', 5),
    ('B', 'D', 4),
    ('B', 'E', 6),
    ('C', 'F', 3),
    ('D', 'G', 2),
    ('E', 'F', 4),
    ('F', 'G', 1)
]

for u, v, weight in edges:
    graph.add_edge(u, v, weight=weight)

print(f"\nV = {{{', '.join(vertices)}}}")
print(f"E = {{{', '.join([f'({u}, {v}, {w})' for u, v, w in edges])}}}")

# a. Gambarkan Grafnya
print("\n" + "="*70)
print("a. Visualisasi Graf Berbobot")
print("="*70)
graph.visualize_graph()

# b. BFS dari simpul A
print("\n" + "="*70)
print("b. Breadth-First Search (BFS) dari simpul A")
print("="*70)
bfs_result = graph.bfs_traversal('A')

# c. DFS rekursif dari simpul A
print("\n" + "="*70)
print("c. Depth-First Search (DFS) Rekursif dari simpul A")
print("="*70)
dfs_result = graph.dfs_traversal('A')

# d. Algoritma Dijkstra dari simpul A
print("\n" + "="*70)
print("d. Algoritma Dijkstra dari simpul A")
print("="*70)

# d.1. Jarak minimum dari A ke seluruh simpul
print("\n1. Jarak minimum dari A ke seluruh simpul:")
print("-" * 50)
dijkstra_distances = graph.dijkstra_semua_simpul('A')

# d.2. Jalur terpendek dari A ke G
print("\n2. Jalur terpendek dari A ke G:")
print("-" * 50)
shortest_path, distance = graph.dijkstra_jalur_terpendek('A', 'G')

print("\n" + "="*70)
print("SELESAI")
print("="*70)
