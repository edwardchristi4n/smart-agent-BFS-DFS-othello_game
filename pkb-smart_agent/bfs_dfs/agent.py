import time 
from .maps import peta_1, peta_2, peta_3
import os
from abc import ABC, abstractmethod

class PathFindingAgent(ABC):
    """
    Kelas abstrak untuk agen pathfinding.
    Menyediakan fungsi dasar untuk menemukan jalur dari titik awal 'S' ke tujuan 'G' 
    pada peta, menampilkan visualisasi, dan melaporkan informasi jalur.
    """
    def __init__(self, env, speed_animation=1):
        """
        Inisialisasi agen.
        env: list 2D yang merepresentasikan peta
        speed_animation: tingkat kecepatan visualisasi (1=Lambat, 2=Sedang, 3=Cepat)
        """
        self.env = env # inisialisasi peta
        self.x, self.y = self.find_symbol('S') # posisi awal agen
        self.goal_x, self.goal_y = self.find_symbol('G') # posisi tujuan
        self.path_direction = "" # string jalur berupa "UP/DOWN/LEFT/RIGHT"
        self.path_coordinate = [] # list koordinat jalur aktual
        self.steps = 0 # langkah aktual yang ditempuh
        self.speed_animation = speed_animation # kecepatan animasi
        
        
    def find_symbol(self, symbol):
        """
        Mencari koordinat dari simbol tertentu di peta.
        symbol: karakter yang dicari, misal 'S' atau 'G'
        Mengembalikan tuple (baris, kolom), atau (-1, -1) jika tidak ditemukan.
        """
        for i, row in enumerate(self.env):
            for j, cell in enumerate(row):
                if cell == symbol:
                    return i, j
        return -1, -1
    
    def clear_screen(self):
        """
        Membersihkan layar terminal.
        Menyesuaikan dengan sistem operasi (Windows / Linux / macOS).
        """
        os.system('cls' if os.name == 'nt' else 'clear') # nt= Windows
    
    
    def display(self, path_direction):
        """
        Menampilkan animasi pergerakan agen di peta.
        path_direction: string berisi arah pergerakan ('U', 'D', 'L', 'R')
        """
        for step in range(len(path_direction)):
            self.clear_screen()
            
            x, y = self.x, self.y # posisi awal agen

            # update posisi agen sesuai arah sampai langkah saat ini
            for move in path_direction[:step+1]:
                if move == "L": y -= 1
                elif move == "R": y += 1
                elif move == "U": x -= 1
                elif move == "D": x += 1

            # cetak peta dengan agen di posisi saat ini
            for i, row in enumerate(self.env):
                for j, col in enumerate(row):
                    if (i, j) == (x, y):
                        print("A ", end="")
                    else:
                        print(col + " ", end="")
                print()

            # delay sesuai kecepatan animasi
            if self.speed_animation == 1: time.sleep(0.8)
            elif self.speed_animation == 2: time.sleep(0.4)
            else: time.sleep(0.2)
            
    @abstractmethod
    def find_path(self, max_steps=10000):
        """
        Metode abstrak untuk menemukan jalur dari start ke goal.
        Diimplementasikan oleh BFSAgent dan DFSAgent.
        max_steps: batas langkah maksimum untuk mencegah infinite loop.
        """
        pass
    
    def reconstruct_coordinates(self, path):
        """
        Mengubah string path_direction menjadi list koordinat aktual.
        path: string arah ('U', 'D', 'L', 'R')
        Mengembalikan list koordinat (tuple).
        """
        coords = [(self.x, self.y)] # Mulai dari posisi awal agen
        row, col = self.x, self.y

        # Iterasi setiap langkah dalam path_direction
        for move in path:
            if move == "L": col -= 1
            elif move == "R": col += 1
            elif move == "U": row -= 1
            elif move == "D": row += 1
            coords.append((row, col))
            self.steps += 1

        return coords
    
    def get_neighbors(self, pos, order="BFS"):
        """
        Mendapatkan semua tetangga yang dapat dilalui dari posisi tertentu.
        pos: tuple (x, y)
        order: menentukan urutan eksplorasi ('BFS' atau 'DFS')
        Mengembalikan list tetangga (x, y) yang dapat dilalui (bukan '#').
        """
        x, y = pos # posisi agen saat ini
        neighbors = [] # list untuk menyimpan tetangga yang valid

        # Tentukan urutan arah gerak berdasarkan BFS atau DFS
        if order.upper() == "BFS":
            deltas = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # Bawah, Kanan, Atas, Kiri
        elif order.upper() == "DFS":
            deltas = [(0, -1), (-1, 0), (0, 1), (1, 0)]  # Kiri, Atas, Kanan, Bawah

        # Periksa setiap tetangga yang mungkin
        for dx, dy in deltas:
            nx, ny = x + dx, y + dy # hitung koordinat tetangga baru
            # Cek apakah tetangga berada di dalam peta dan bukan tembok
            if 0 <= nx < len(self.env) and 0 <= ny < len(self.env[0]) and self.env[nx][ny] != '#':
                neighbors.append((nx, ny))

        return neighbors
    
    def run(self):
        """
        Menjalankan proses pencarian jalur dan visualisasi.
        Menampilkan jalur yang ditemukan dan laporan akhir.
        Mengembalikan jumlah langkah aktual yang ditempuh.
        """
        self.find_path() # memanggil fungsi yang diimplementasikan BFS / DFS
        if self.path_direction == '': # Jika jalur tidak ditemukan
            print("Pencarian selesai. Jalur tidak ditemukan.")
            self.display(self.path_direction)  # masih di posisi awal
            print(f"Agen tetap di posisi awal: ({self.x}, {self.y})")
            coords = [(self.x, self.y)]  # hanya posisi awal
            print(f"List Pergerakan Aktual Agen: {coords}")
            return self.steps

        # Jika jalur ditemukan
        print(f"\nPencarian selesai. Jalur ditemukan ({len(self.path_direction)} langkah potensial).")
        print("Memulai simulasi pergerakan agen...")
        time.sleep(3)

        # Visualisasi pergerakan agen step-by-step
        self.display(self.path_direction)

        # Tampilkan hasil akhir
        self.report_info()
        
        return self.steps
    
    def report_info(self):
        """
        Menampilkan laporan informasi agen setelah pencarian selesai:
        - Posisi awal dan tujuan
        - Jalur arah
        - Jumlah langkah aktual
        - List koordinat jalur
        - Kecepatan animasi
        """
        if self.speed_animation == 1:
            anim_time = 0.8
            anim_desc = "Lambat"
        elif self.speed_animation == 2:
            anim_time = 0.4
            anim_desc = "Sedang"
        else:
            anim_time = 0.2
            anim_desc = "Cepat"
            
        print("\n===== LAPORAN INFORMASI AGEN =====")
        if (self.x, self.y) == (self.goal_x, self.goal_y): print(f"Agen berhasil mencapai tujuan dalam {self.steps} langkah aktual.")
        else: print(f"Agen berhenti di ({self.goal_x},{self.goal_y}) setelah {self.steps} langkah aktual.")
        print(f"List Pergerakan Aktual Agen: {self.path_coordinate}")
        print(f"\nPosisi awal agen: ({self.x}, {self.y})")
        print(f"Tujuan agen: ({self.goal_x}, {self.goal_y})")
        if self.path_direction:
            arrow_map = {'R': '→', 'L': '←', 'U': '↑', 'D': '↓'}
            arrows = ''.join(arrow_map.get(ch, ch) for ch in self.path_direction)
            print(f"Jalur arah: {arrows}")
        else:
            print("Jalur arah: Tidak ada jalur")
        print(f"Jumlah langkah aktual: {self.steps}")
        print(f"\nKecepatan animasi: {anim_desc} ({anim_time} detik per langkah)")
        print("==================================\n")


    
# if __name__ == "__main__":
#     agent = BFSAgent(peta_3)

#     # 2. Jalankan pencarian jalur
#     agent.find_path()  # Mengisi path_direction dan path_coordinate

#     # 3. Jalankan simulasi pergerakan agen dengan visualisasi
#     total_steps = agent.run()  # Mengembalikan total langkah aktual

#     # 4. Tampilkan hasil
#     print("Path arah:", agent.path_direction)       # string arah, misal "DRRUD..."
#     print("Total langkah:", total_steps)           # jumlah langkah aktual
#     print("Koordinat jalur:", agent.path_coordinate)  # list koordinat
#     print("Start:", (agent.x, agent.y))
#     print("Goal:", (agent.goal_x, agent.goal_y))