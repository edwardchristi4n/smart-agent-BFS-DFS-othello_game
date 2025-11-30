from collections import deque
from .agent import PathFindingAgent
from .maps import peta_1, peta_2, peta_3

class BFSAgent(PathFindingAgent):
    def find_path(self, max_steps=10000):
        """
        Melakukan pencarian jalur menggunakan algoritma Breadth-First Search (BFS).
        BFS menjamin jalur yang ditemukan adalah jalur terpendek (minimum langkah).

        max_steps: batas langkah keamanan agar BFS tidak infinite loop.
        """
        q = deque() #struktur data queue BFS berisi pasangan: (string_jalur, posisi_sekarang)
        q.append(('', (self.x, self.y))) # mulai dari titik 'S' dengan path kosong
        
        visited = set() # menyimpan jalur yang sudah dikunjungi agar tidak diulang
        steps_count = 0 # counter untuk mencegah BFS berjalan terlalu lama

        while q and steps_count < max_steps:
            steps_count += 1
            path, (row, col) = q.popleft() # ambil elemen pertama dari antrian (FIFO)
            
            if (row, col) in visited: # Jika posisi ini sudah pernah dikunjungi, maka lewati
                continue
            visited.add((row, col))

            # Jika mencapai goal, maka simpan jalur dan koordinat lalu hentikan
            if (row, col) == (self.goal_x, self.goal_y):
                self.path_direction = path
                self.path_coordinate = self.reconstruct_coordinates(path)
                return path

            for n_row, n_col in self.get_neighbors((row, col), "BFS"): # eksplorasi tetangga sesuai urutan BFS
                move = ''
                if n_row < row: move = 'U'
                elif n_row > row: move = 'D'
                elif n_col < col: move = 'L'
                elif n_col > col: move = 'R'
                
                q.append((path + move, (n_row, n_col))) # enqueue jalur dan posisi baru ke queue BFS 

        return None # Jika BFS selesai tanpa menemukan tujuan

if __name__ == "__main__":
    agent = BFSAgent(peta_3)
    agent.find_path()
    agent.run()
    # animasi
    agent.display(agent.path_direction)
    
    print("Path:", agent.path_direction)
    print("Steps:", agent.steps)
    print("Coordinates:", agent.path_coordinate)
    print("Start:", agent.x, agent.y)
    print("Goal:", agent.goal_x, agent.goal_y)
