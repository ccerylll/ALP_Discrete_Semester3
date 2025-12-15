# Graf Analysis Project - ALP Discrete Mathematics

## 📝 Deskripsi Project

Project ini merupakan implementasi analisis graf menggunakan Python dengan library NetworkX dan Matplotlib. Project ini menyediakan berbagai metode untuk menganalisis graf tak berarah (undirected graph), termasuk visualisasi, pencarian jalur terpendek, traversal (BFS & DFS), dan analisis properti graf.

## 🎯 Fitur Utama

### 1. **Visualisasi Graf**
- Menampilkan graf secara visual dengan node dan edge
- Menampilkan bobot (weight) pada setiap edge
- Visualisasi jalur terpendek dengan highlight warna merah

### 2. **Analisis Properti Graf**
- **Derajat Simpul**: Menghitung derajat setiap simpul dalam graf
- **Deteksi Cycle**: Mengidentifikasi apakah graf memiliki cycle
- **Konektivitas**: Memeriksa apakah graf connected atau terpisah

### 3. **Algoritma Pencarian Jalur**
- **Dijkstra Algorithm**: Mencari jalur terpendek berdasarkan bobot
- **BFS (Breadth-First Search)**: Traversal level-by-level
- **DFS (Depth-First Search)**: Traversal rekursif depth-first

## 🛠️ Requirements

### Library yang Diperlukan:
```bash
pip install networkx
pip install matplotlib
```

### Versi Python:
- Python 3.7 atau lebih tinggi

## 📦 Struktur File

```
alp discrete/
│
├── main.py                    # File utama dengan class Graf dan contoh penggunaan
├── ALP_Soal3.py              # Solusi Soal 1 - Graf Tak Berarah
├── ALP_Soal3_Problem3.py     # Solusi Soal 3 - BFS, DFS, dan Dijkstra
└── README.md                  # Dokumentasi project (file ini)
```

## 🚀 Cara Penggunaan

### 1. **Instalasi Library**
```bash
pip install networkx matplotlib
```

### 2. **Import Class Graf**
```python
from main import Graf

# Atau copy class Graf ke file Anda
```

### 3. **Membuat Graf Baru**
```python
# Inisialisasi graf
graph = Graf()

# Tambahkan simpul (nodes)
graph.add_node('A')
graph.add_node('B')
graph.add_node('C')

# Tambahkan sisi (edges) dengan bobot
graph.add_edge('A', 'B', weight=4.5)
graph.add_edge('B', 'C', weight=3.2)
```

### 4. **Visualisasi Graf**
```python
# Menampilkan graf
graph.visualize_graph()
```

### 5. **Analisis Graf**

#### Menghitung Derajat Simpul
```python
graph.tentukan_derajat_simpul()
# Output: Derajat setiap simpul beserta nilai derajatnya
```

#### Cek Cycle
```python
graph.cek_cycle()
# Output: Informasi apakah graf memiliki cycle atau tidak
```

#### Cek Konektivitas
```python
graph.cek_connected()
# Output: Informasi apakah graf connected atau memiliki komponen terpisah
```

### 6. **Algoritma Traversal**

#### BFS (Breadth-First Search)
```python
graph.bfs_traversal('A')
# Output: Urutan kunjungan BFS dari simpul A
```

#### DFS (Depth-First Search)
```python
graph.dfs_traversal('A')
# Output: Urutan kunjungan DFS rekursif dari simpul A
```

### 7. **Algoritma Dijkstra**

#### Jarak Minimum ke Semua Simpul
```python
graph.dijkstra_semua_simpul('A')
# Output: Jarak minimum dari A ke semua simpul lainnya
```

#### Jalur Terpendek Antar Dua Simpul
```python
graph.dijkstra_jalur_terpendek('A', 'G')
# Output: Jalur terpendek dari A ke G beserta total jaraknya
```

#### Visualisasi Jalur Terpendek
```python
graph.visual_shortest_path('A', 'G')
# Output: Visualisasi graf dengan jalur terpendek di-highlight
```

## 📚 Contoh Lengkap

### Contoh 1: Graf Sederhana
```python
graph = Graf()

# Tambahkan nodes
for node in ['A', 'B', 'C', 'D']:
    graph.add_node(node)

# Tambahkan edges dengan bobot
graph.add_edge('A', 'B', weight=2)
graph.add_edge('B', 'C', weight=3)
graph.add_edge('C', 'D', weight=1)
graph.add_edge('A', 'D', weight=5)

# Visualisasi
graph.visualize_graph()

# Analisis
graph.tentukan_derajat_simpul()
graph.cek_cycle()
graph.cek_connected()
```

### Contoh 2: Pencarian Jalur
```python
# BFS dan DFS
graph.bfs_traversal('A')
graph.dfs_traversal('A')

# Dijkstra
graph.dijkstra_semua_simpul('A')
graph.dijkstra_jalur_terpendek('A', 'D')
```

## 📋 Deskripsi Assignment

### **Soal 1 - Graf Tak Berarah, Derajat, dan Konektivitas**
File: `ALP_Soal3.py`

**Diberikan:**
- V = {A, B, C, D, E, F}
- E = {(A, B), (A, C), (B, D), (C, E), (D, E), (E, F), (C, F)}

**Tasks:**
1. Gambarkan graf berdasarkan himpunan sisi
2. Tentukan derajat setiap simpul
3. Tentukan apakah graf memiliki cycle
4. Tentukan apakah graf connected

**Cara Menjalankan:**
```bash
python ALP_Soal3.py
```

### **Soal 3 - BFS, DFS, dan Dijkstra**
File: `ALP_Soal3_Problem3.py`

**Diberikan Graf Berbobot:**
- V = {A, B, C, D, E, F, G}
- E = {(A, B, 2), (A, C, 5), (B, D, 4), (B, E, 6), (C, F, 3), (D, G, 2), (E, F, 4), (F, G, 1)}

**Tasks:**
1. Gambarkan graf berbobot
2. BFS dari simpul A
3. DFS rekursif dari simpul A (urutan alfabet)
4. Dijkstra dari simpul A:
   - Jarak minimum ke seluruh simpul
   - Jalur terpendek dari A ke G

**Cara Menjalankan:**
```bash
python ALP_Soal3_Problem3.py
```

## 📊 Method Reference

| Method | Parameter | Return | Deskripsi |
|--------|-----------|--------|-----------|
| `add_node(node)` | node | None | Menambahkan simpul ke graf |
| `add_edge(u, v, weight)` | u, v, weight | None | Menambahkan edge dengan bobot |
| `visualize_graph()` | - | None | Menampilkan visualisasi graf |
| `tentukan_derajat_simpul()` | - | dict | Menghitung derajat setiap simpul |
| `cek_cycle()` | - | bool | Mengecek apakah ada cycle |
| `cek_connected()` | - | bool | Mengecek konektivitas graf |
| `bfs_traversal(start)` | start | list | BFS traversal dari node awal |
| `dfs_traversal(start)` | start | list | DFS traversal rekursif |
| `dijkstra_semua_simpul(start)` | start | dict | Jarak minimum ke semua simpul |
| `dijkstra_jalur_terpendek(start, end)` | start, end | tuple | Jalur terpendek dan jaraknya |
| `shortest_path(start, end)` | start, end | list | Jalur terpendek (Dijkstra) |
| `visual_shortest_path(start, end)` | start, end | None | Visualisasi jalur terpendek |

## 💡 Tips Penggunaan

1. **Visualisasi**: Pastikan matplotlib sudah terinstall untuk melihat visualisasi graf
2. **Bobot Edge**: Jika tidak memberikan parameter `weight`, default adalah 1
3. **Urutan Alfabet**: BFS dan DFS akan mengunjungi tetangga berdasarkan urutan alfabet
4. **Node Labels**: Bisa menggunakan string ('A', 'B') atau integer (1, 2, 3)

## 🔍 Troubleshooting

### Error: ModuleNotFoundError
```bash
# Install library yang dibutuhkan
pip install networkx matplotlib
```

### Graf Tidak Muncul
- Pastikan `plt.show()` dipanggil
- Periksa apakah ada error pada terminal
- Coba jalankan dengan Python IDLE atau Jupyter Notebook

### Node Tidak Terhubung
- Pastikan sudah menambahkan edge antara node yang ingin dihubungkan
- Gunakan `cek_connected()` untuk memeriksa konektivitas

## 👨‍💻 Author

Project ini dibuat untuk keperluan assignment Algoritma dan Pemrograman - Discrete Mathematics.

## 📄 License

Educational Purpose Only - Free to use and modify.

---

**Last Updated:** December 2025
