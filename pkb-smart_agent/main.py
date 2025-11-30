from bfs_dfs.bfs import BFSAgent
from bfs_dfs.dfs import DFSAgent
from bfs_dfs.maps import peta_1, peta_2, peta_3 
from bfs_dfs.tkinter_visualization import TkinterVisualizer
import os
from othello.othello import play_human_vs_ai, play_ai_vs_ai  
from easyAI import Human_Player, AI_Player, Negamax, SSS

def showGameMenu(): #Menampilkan menu utama game
    os.system('cls' if os.name == 'nt' else 'clear') #Pengecekan sistem operasi untuk membersihkan layar

    print("╔" + "═" * 48 + "╗")
    print("║{:^48}║".format("PATHFINDING GAME & SIMULATION"))
    print("║{:^48}║".format("BFS & DFS EXPLORATION AND OTHELLO GAME"))
    print("╠" + "═" * 48 + "╣")
    print("║                                                ║")
    print("║ 1. Mulai Permainan (Pencarian BFS & DFS)       ║")
    print("║                                                ║")
    print("║ 2. Mulai Permainan (Game Othello)              ║")
    print("║                                                ║")
    print("║ 0. Keluar                                      ║")

    print("╚" + "═" * 48 + "╝")
    
def showVisualizationMenu():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("╔" + "═" * 40 + "╗")
    print("║{:^40}║".format("VISUALISASI AGENT"))
    print("╠" + "═" * 40 + "╣")
    print("║ 1. Visualisasi BFS                     ║")
    print("║ 2. Visualisasi DFS                     ║")
    print("║ 0. Kembali                             ║")
    print("╚" + "═" * 40 + "╝")

def showSubMenu1(pilihanPeta, speed):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("╔" + "═" * 55 + "╗")
    print("║{:^55}║".format("BFS & DFS EXPLORATION"))
    print("╠" + "═" * 55 + "╣")
    print(f"║ Kecepatan Visualisasi: x{speed}                             ║")
    print("║                                                       ║")
    print("║ 1. Mulai Permainan (BFS)                              ║")
    print("║                                                       ║")
    print("║ 2. Mulai Permainan (DFS)                              ║")
    print("║                                                       ║")
    print(f"║ 3. Pilih Peta (Peta terpilih: {pilihanPeta})                      ║")
    print("║                                                       ║")
    print("║ 4. Tampilkan Peta Saat Ini                            ║")
    print("║                                                       ║")
    print("║ 5. Visualisasi Peta                                   ║")
    print("║                                                       ║")
    print("║ [+] Tingkatkan Kecepatan  [-] Kurangi Kecepatan       ║") 
    print("║                                                       ║")
    print("║ 0. Kembali                                            ║")
    print("╚" + "═" * 55 + "╝")

def othelloMenu():
    os.system("cls" if os.name == "nt" else "clear")

    print("╔" + "═" * 70 + "╗")
    print("║{:^70}║".format("OTHELLO / REVERSI"))
    print("╠" + "═" * 70 + "╣")
    print("║ 1. Human (You) vs AI                                                 ║")
    print("║                                                                      ║")
    print("║ 2. AI Negamax vs AI State Space Search* (Simulation)                 ║")
    print("║                                                                      ║")
    print("║ 0. Kembali                                                           ║")
    print("╚" + "═" * 70 + "╝")


def chooseDifficulty():
    print("\n\t1. Easy")
    print("\n\t2. Medium")
    print("\n\t3. Hard")

def clearScreen(): #Fungsi untuk membersihkan layar
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
        
def main():
    environment_map = peta_1 
    pilihanPeta = 1
    
    pilihan = -1 #default value untuk masuk ke loop
    subMenu1 = '\0'

    speed = 1
    while pilihan != 0:
        showGameMenu() #Menampilkan menu utama game
        pilihan = int(input("\nPilihan : ")) #Mengambil input pilihan dari user

        match pilihan:
            case 1:
                subMenu1 = ''
                while subMenu1 != '0':
                    showSubMenu1(pilihanPeta, speed) #Menampilkan submenu 1
                    subMenu1 = input("\n\tPilihan : ")
                    match subMenu1:
                        case '1':
                            print("\n\t=== Menjalankan BFS Agent ===")
                            agent = BFSAgent(environment_map, speed)
                            agent.run()
                            input("\n\tTekan Enter Untuk Lanjut...")
                            
                        case '2':
                            print("\n\t=== Menjalankan DFS Agent ===")
                            agent = DFSAgent(environment_map, speed)
                            agent.run()
                            input("\n\tTekan Enter Untuk Lanjut...")
                        
                        case '3':
                            print("\n\t=== Memilih Peta ===")
                            pilihanPeta = int(input("Pilih Peta (1/2/3): "))
                            if pilihanPeta == 1:
                                environment_map = peta_1
                            elif pilihanPeta == 2:
                                environment_map = peta_2
                            elif pilihanPeta == 3:
                                environment_map = peta_3
                            else:
                                print("Pilihan peta tidak valid. Menggunakan peta default (Peta 1).")
                                environment_map = peta_1
                            input("\n\tTekan Enter Untuk Lanjut...")

                        case '4':
                            print("\n\t=== Menampilkan Peta Saat Ini ===")
                            for row in environment_map:
                                print(" ".join(row))
                            input("\n\tTekan Enter untuk kembali...")
                            
                        case '5': # Sub-menu untuk visualisasi  
                                choice_viz = ''
                                while choice_viz != '0':
                                    showVisualizationMenu()
                                    choice_viz = input("\n\tPilihan : ")

                                    match choice_viz:
                                        case '1':
                                            print("\n\t=== Visualisasi BFS ===")
                                            agent = BFSAgent(environment_map, speed)
                                            agent.find_path()
                                            viz = TkinterVisualizer(environment_map, agent.path_coordinate)
                                            if agent.speed_animation == 1: viz.animate(0.8)
                                            elif agent.speed_animation == 2: viz.animate(0.4)
                                            else: viz.animate(0.2)
                                            agent.report_info()
                                            input("\n\tTekan Enter untuk kembali...")

                                        case '2':
                                            print("\n\t=== Visualisasi DFS ===")
                                            agent = DFSAgent(environment_map, speed)
                                            agent.find_path()
                                            viz = TkinterVisualizer(environment_map, agent.path_coordinate)
                                            if agent.speed_animation == 1: viz.animate(0.8)
                                            elif agent.speed_animation == 2: viz.animate(0.4)
                                            else: viz.animate(0.2)
                                            agent.report_info()
                                            input("\n\tTekan Enter untuk kembali...")

                                        case '0':
                                            break

                                        case _:
                                            input("\n\t[!] Menu Tidak Tersedia [!]")

                        case '+':
                            if(speed == 1 or speed == 2):
                                speed = speed + 1
                                input(f"\n\tKecepatan Bertambah Menjadi {speed}")
                            elif (speed == 3):
                                input("\n\tKecepatan Sudah Dalam Batas Maksimal")
                                
                        case '-':
                            if(speed == 3 or speed == 2):
                                speed = speed - 1
                                input(f"\n\tKecepatan Berkurang Menjadi {speed}")
                            elif (speed == 1):
                                input("\n\tKecepatan Sudah Dalam Batas Minimal")

                        case '0': #Kembali ke menu utama
                            input("\n\tTekan Enter untuk kembali...")

                        case _:
                            input("\n\t[!] Menu Tidak Tersedia [!]")


            case 2:
                pilihanOthello = '\0'
                while pilihanOthello != '0':
                    othelloMenu()
                    pilihanOthello = input("\n\tPilihan : ")

                    match pilihanOthello:
                        case '1':
                            print("\n\tMode: Human (1) vs AI (2)")
                            print("\n\tYou are Player 1 (1)")
                            print("\n\tChoose Difficulties level:")
                            chooseDifficulty()
                            difficulty = (input("\n\tLevel Choice: "))
                            play_human_vs_ai(difficulty)
                            input("\n\tTekan Enter untuk kembali...")

                        case '2':
                            print("\n\tMode: AI 1 (1) vs AI 2 (2)")
                            print("\n\tPlayer 1 (1) using Negamx")
                            print("\n\tPlayer 2 (2) using SSS")
                            print("\n\tChoose simulation level:")
                            chooseDifficulty()
                            difficulty = (input("\n\tLevel Choice: "))
                            play_ai_vs_ai(difficulty)
                            input("\n\tTekan Enter untuk kembali...")

                        case '0':
                            input("\n\tTekan Enter untuk kembali...")
                            break  

                        case _:
                            input("\n\t[!] Menu Tidak Tersedia [!]")

            case 0:
                print("\n\t[~] Keluar dari program. Terima kasih telah bermain! [~]\n")
                
            case _:
                input("\n\t[!] Menu Tidak Tersedia [!]")
            

    
if __name__ == "__main__":
    main()