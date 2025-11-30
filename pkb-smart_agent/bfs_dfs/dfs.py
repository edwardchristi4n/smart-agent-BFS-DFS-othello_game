from .agent import PathFindingAgent
from .maps import peta_1, peta_2, peta_3

class DFSAgent(PathFindingAgent):
    def find_path(self, max_steps=10000):
        """
        Melakukan pencarian jalur menggunakan Depth-First Search (DFS).
        DFS menggunakan struktur data stack (LIFO) dan mengeksplorasi jalur sampai "dalam"
        sebelum kembali (backtracking).

        max_steps: batas pengaman agar DFS tidak terus berjalan tanpa henti.
        """   
        stack = []  # struktur data stack DFS berisi pasangan: (string_jalur, posisi_sekarang)
        stack.append(('', (self.x, self.y)))  # mulai dari titik 'S' dengan path kosong
        
        visited = set() # menyimpan node yang sudah dikunjungi
        steps_count = 0

        while stack and steps_count < max_steps:
            steps_count += 1
            
            path, (row, col) = stack.pop() # ambil elemen paling terakhir (LIFO)

            if (row, col) in visited: # jika posisi ini sudah pernah dikunjungi, maka lewati
                continue
            visited.add((row, col))

            if (row, col) == (self.goal_x, self.goal_y): # jika mencapai titik tujuan, selesai
                self.path_direction = path
                self.path_coordinate = self.reconstruct_coordinates(path)
                return path

            for n_row, n_col in self.get_neighbors((row, col), "DFS"):  # telusuri tetangga sesuai urutan DFS
                move = ''
                if n_row < row: move = 'U'
                elif n_row > row: move = 'D'
                elif n_col < col: move = 'L'
                elif n_col > col: move = 'R'

                if (n_row, n_col) not in visited:  # hanya tambahkan yang belum dikunjungi (opsional di DFS)
                    stack.append((path + move, (n_row, n_col))) # push ke stack jalur dan posisi baru ke queue BFS 
                    
        return None # Jika DFS selesai tanpa menemukan tujuan


if __name__ == "__main__":
    agent = DFSAgent(peta_3)
    agent.find_path()
    
    print("Path:", agent.path_direction)
    print("Steps:", agent.steps)
    print("Coordinates:", agent.path_coordinate)
    print("Start:", agent.x, agent.y)
    print("Goal:", agent.goal_x, agent.goal_y)
    
    # animasi
    agent.display(agent.path_direction)
