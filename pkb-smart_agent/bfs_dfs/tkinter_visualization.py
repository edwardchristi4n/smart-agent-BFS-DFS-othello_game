import tkinter as tk
import time
from .maps import peta_1, peta_2, peta_3

class TkinterVisualizer:
    def __init__(self, env, path_coords, cell_size=30):
        """
        Visualisasi pergerakan agen menggunakan Tkinter.
        
        env         : matrix peta (list of list)
        path_coords : list tuple koordinat hasil pencarian jalur
        cell_size   : ukuran setiap sel grid secara pixel
        """
        self.env = env # inisialisasi peta
        self.path_coords = path_coords # inisialisasi jalur koordinat
        self.cell_size = cell_size # inisialisasi ukuran kolom
        
        # hitung jumlah baris dan kolom dari peta
        self.rows = len(env)
        self.cols = len(env[0])

        self.root = tk.Tk()  # membuat window
        self.root.title("Visualisasi Agen - Tkinter")

        # canvas tempat menggambar grid dan animasi agen
        self.canvas = tk.Canvas(self.root, 
                                width=self.cols*cell_size, 
                                height=self.rows*cell_size) 
        self.canvas.pack()

        # dict untuk menyimpan id tiap sel grid
        self.rects = {}
        
        # menggambar seluruh grid peta
        self.draw_grid()

    def draw_grid(self):
        """
        Menggambar grid berdasarkan peta (env):
        
        - '#'     => blok hitam (penghalang)
        - 'S'     => start warna orange
        - 'G'     => goal warna hijau
        - lainnya => sel kosong putih
        """
        for i in range(self.rows):
            for j in range(self.cols):
                # (x1, y1)      (x2, y1)
                #
                # (x1, y2)      (x2, y2)
                x1, y1 = j*self.cell_size, i*self.cell_size # titik kiri-atas
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size # titik kanan-bawah
                
                # Tentukan warna berdasarkan simbol peta
                color = "white"
                if self.env[i][j] == '#':
                    color = "black"
                elif self.env[i][j] == 'S':
                    color = "orange"
                elif self.env[i][j] == 'G':
                    color = "green"
                    
                # Simpan id kolom agar bisa diubah warnanya nanti
                self.rects[(i,j)] = self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

    def color_cell(self, i, j, color):
        """
        Mengubah warna kolom sel tertentu di peta.
        """
        self.canvas.itemconfig(self.rects[(i,j)], fill=color)

    def animate(self, speed=0.5):
        """
        Menjalankan animasi pergerakan agen di sepanjang jalur path_coords.

        speed : waktu jeda tiap langkah (detik)
        """
        agent = self.canvas.create_oval(0, 0, self.cell_size, self.cell_size, fill="brown") # gambar agen sebagai lingkaran (oval)
        start_pos = self.path_coords[0] # posisi awal agen

        for idx, (i, j) in enumerate(self.path_coords): # gerakkan agen dari satu koordinat ke koordinat berikutnya
            # hitung posisi pixel untuk agen
            x1, y1 = j*self.cell_size, i*self.cell_size 
            x2, y2 = x1 + self.cell_size, y1 + self.cell_size
            self.canvas.coords(agent, x1, y1, x2, y2) # pindahkan agent ke posisi baru

            # warnai sel sebelumnya menjadi biru muda (jejak langkah) kecuali sel posisi awal
            if idx > 0:
                prev_i, prev_j = self.path_coords[idx-1]
                if (prev_i, prev_j) != start_pos:
                    self.canvas.itemconfig(self.rects[(prev_i, prev_j)], fill="light blue") 

            self.root.update() # update tampilan GUI
            time.sleep(speed) # delay antar langkah agar terlihat animasi

        self.root.mainloop() # menjalankan


if __name__ == "__main__":

    path_coords = [(1, 1), (2, 1), (2, 2), (2, 3), (2, 4), (3, 4),
                   (4, 4), (4, 5), (4, 6), (5, 6), (6, 6), (6, 7),
                   (6, 8), (6, 9), (6, 10), (6, 11), (6, 12), (6, 13),
                   (6, 14), (7, 14), (7, 15), (7, 16), (7, 17), (6, 17),
                   (6, 18), (6, 19), (7, 19), (7, 20), (8, 20), (8, 21),
                   (8, 22), (8, 23), (8, 24), (8, 25), (8, 26), (8, 27),
                   (8, 28)]
    viz = TkinterVisualizer(peta_2, path_coords)
    viz.animate(speed=0.3)
