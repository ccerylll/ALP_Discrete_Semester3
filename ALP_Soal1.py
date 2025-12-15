from main import Graf

# Soal 1 — Graf Tak Berarah, Derajat, dan Konektivitas
print("="*60)
print("SOAL 1 — GRAF TAK BERARAH, DERAJAT, DAN KONEKTIVITAS")
print("="*60)

# Membuat graf
graph = Graf()

# Menambahkan simpul (vertices)
vertices = ['A', 'B', 'C', 'D', 'E', 'F']
for v in vertices:
    graph.add_node(v)

# Menambahkan sisi (edges)
edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'E'), 
         ('D', 'E'), ('E', 'F'), ('C', 'F')]
for u, v in edges:
    graph.add_edge(u, v)

print(f"\nV = {{{', '.join(vertices)}}}")
print(f"E = {{{', '.join([f'({u}, {v})' for u, v in edges])}}}")

# a. Gambarkan graf berdasarkan himpunan sisi di atas
print("\n" + "="*60)
print("a. Visualisasi Graf")
print("="*60)
graph.visualize_graph()

# b. Tentukan derajat setiap simpul
print("\n" + "="*60)
print("b. Derajat Setiap Simpul")
print("="*60)
graph.tentukan_derajat_simpul()

# c. Tentukan apakah graf memiliki cycle
print("\n" + "="*60)
print("c. Cek Cycle")
print("="*60)
graph.cek_cycle()

# d. Tentukan apakah graf ini connected
print("\n" + "="*60)
print("d. Cek Konektivitas")
print("="*60)
graph.cek_connected()

print("\n" + "="*60)
print("SELESAI")
print("="*60)
