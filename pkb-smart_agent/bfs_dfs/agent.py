import time 
from .maps import peta_1, peta_2, peta_3
import os
import platform
from abc import ABC, abstractmethod

class PathFindingAgent(ABC):
    
    def __init__(self, env, speed_animation=1):
        self.env = env
        self.x, self.y = self.find_symbol('S')
        self.goal_x, self.goal_y = self.find_symbol('G')
        self.path_direction = ""
        self.path_coordinate = []
        self.steps = 0
        self.speed_animation = speed_animation
        
        
    def find_symbol(self, symbol):
        for i, row in enumerate(self.env):
            for j, cell in enumerate(row):
                if cell == symbol:
                    return i, j
        return -1, -1
    
    def clear_screen(self):
        if platform.system() == "Windows":
            os.system('cls')
        else:
            os.system('clear')
    
    
    def display(self, path_direction):
        for step in range(len(path_direction)):
            self.clear_screen()
            
            x, y = self.x, self.y 

            for move in path_direction[:step+1]:
                if move == "L": y -= 1
                elif move == "R": y += 1
                elif move == "U": x -= 1
                elif move == "D": x += 1

            for i, row in enumerate(self.env):
                for j, col in enumerate(row):
                    if (i, j) == (x, y):
                        print("A ", end="")
                    else:
                        print(col + " ", end="")
                print()

            if self.speed_animation == 1: time.sleep(0.8)
            elif self.speed_animation == 2: time.sleep(0.4)
            else: time.sleep(0.2)
            
    @abstractmethod
    def find_path(self, max_steps=10000):
        pass
    
    def reconstruct_coordinates(self, path):
        coords = [(self.x, self.y)]
        row, col = self.x, self.y

        for move in path:
            if move == "L": col -= 1
            elif move == "R": col += 1
            elif move == "U": row -= 1
            elif move == "D": row += 1
            coords.append((row, col))
            self.steps += 1

        return coords
    
    def get_neighbors(self, pos, order="BFS"):
        x, y = pos
        neighbors = []

        if order.upper() == "BFS":
            deltas = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # Bawah, Kanan, Atas, Kiri
        elif order.upper() == "DFS":
            deltas = [(0, -1), (-1, 0), (0, 1), (1, 0)]  # Kiri, Atas, Kanan, Bawah

        for dx, dy in deltas:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(self.env) and 0 <= ny < len(self.env[0]) and self.env[nx][ny] != '#':
                neighbors.append((nx, ny))

        return neighbors
    
    def run(self):
        self.find_path()
        if self.path_direction == '':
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