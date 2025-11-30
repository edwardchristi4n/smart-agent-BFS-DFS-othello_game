from easyAI import TwoPlayerGame, Human_Player, AI_Player, Negamax, SSS
import time
import os


# Fungsi untuk membersihkan layar agar tampilan lebih rapi
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


class Othello(TwoPlayerGame): 
    """
    Implementasi Game Othello 8x8.
    Player 1 = simbol '1'
    Player 2 = simbol '2'
    Titik kosong = '.'
    """
    
    def __init__(self, players, board=None):
        self.players = players  # Menyimpan Player 1 dan 2 (AI atau Human)
        
        # Jika papan belum dibuat, buat papan 8x8 berisi '.'
        self.board = board if board else [['.' for _ in range(8)] for _ in range(8)]
        
        # Jika board kosong, isi empat bidak awal di tengah
        if board is None:
            self.board[3][3] = '1'
            self.board[3][4] = '2'
            self.board[4][3] = '2'
            self.board[4][4] = '1'
        
        self.current_player = 1  # Pemain 1 mulai duluan
    
    def possible_moves(self): # Menghasilkan daftar langkah valid untuk pemain sekarang
        moves = [] #Menyimpan langkah
        board = self.board #Menyimpan papan saat ini
        player = str(self.current_player) #Simbol pemain sekarang
        opponent = '2' if self.current_player == 1 else '1' #Simbol lawan

        for r in range(8): #Looping baris
            for c in range(8): #Looping kolom
                if board[r][c] != '.': #Kalau bukan titik kosong, lewati
                    continue
                if self._is_valid_move_fast(r, c, player, opponent): #Cek langkah valid
                    moves.append(f"{chr(65+r)}{c+1}") #Ubah ke format 'A1', 'B3', dst dan simpan

        return moves if moves else ["pass"] #Kalau tidak ada langkah valid, return "pass"


    def _is_valid_move_fast(self, row, col, player, opponent): #Fungsi cek langkah valid
        board = self.board
        directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)] #cek ke delapan arah

        for dr, dc in directions: #Looping ke delapan arah
            r, c = row+dr, col+dc #Mulai dari posisi sekitar (row,col)
            found = False

            # langsung berhenti kalau keluar papan atau titik
            if not (0 <= r < 8 and 0 <= c < 8):
                continue
            if board[r][c] != opponent:
                continue

            # lanjut scan bidak
            while 0 <= r < 8 and 0 <= c < 8:
                if board[r][c] == '.':
                    break
                if board[r][c] == opponent:
                    found = True
                elif board[r][c] == player and found:
                    return True
                elif board[r][c] == player:
                    break
                r += dr
                c += dc

        return False

    
    def make_move(self, move):
        if move == "pass":
            return  # Tidak ada langkah valid
        
        # Ubah 'A1' jadi koordinat array
        row = ord(move[0]) - 65
        col = int(move[1:]) - 1
        
        # Tempatkan bidak
        self.board[row][col] = str(self.current_player)
        self.flip_pieces(row, col)  # Balik bidak lawan
    
    def flip_pieces(self, row, col):
        opponent = '2' if self.current_player == 1 else '1'
        player = str(self.current_player)
        
        # 8 arah pembalikan bidak
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
                      (0, 1), (1, -1), (1, 0), (1, 1)]
        
        # Cek tiap arah apakah ada bidak lawan yang harus dibalik
        for dr, dc in directions:
            pieces_to_flip = []  # Menyimpan lokasi bidak lawan
            
            r, c = row + dr, col + dc
            
            while 0 <= r < 8 and 0 <= c < 8:
                if self.board[r][c] == '.':
                    break
                elif self.board[r][c] == opponent:
                    pieces_to_flip.append((r, c))
                elif self.board[r][c] == player:
                    # Jika ketemu bidak sendiri setelah bidak lawan → flip
                    for flip_r, flip_c in pieces_to_flip:
                        self.board[flip_r][flip_c] = player
                    break
                r += dr
                c += dc
    
    def show(self):
        # Menampilkan papan ke terminal
        print("\n  1 2 3 4 5 6 7 8")
        for i, row in enumerate(self.board):
            print(f"{chr(65 + i)} {' '.join(row)}")
        print()
    
    def lose(self):
        return False
    
    def is_over(self):
        # Game selesai jika papan penuh
        if '.' not in [cell for row in self.board for cell in row]:
            return True
        
        # Cek apakah pemain sekarang punya gerakan
        current_moves = self.possible_moves()
        current_has_moves = current_moves[0] != "pass"
        
        # Cek apakah pemain lawan punya gerakan
        original_player = self.current_player
        self.current_player = 2 if self.current_player == 1 else 1
        opponent_moves = self.possible_moves()
        opponent_has_moves = opponent_moves[0] != "pass"
        self.current_player = original_player
        
        # Jika keduanya tidak punya gerakan → game over
        return not current_has_moves and not opponent_has_moves
    
    def scoring(self):
        # Digunakan AI untuk menilai posisi
        player = str(self.current_player)
        opponent = '2' if self.current_player == 1 else '1'
        
        # Hitung selisih jumlah bidak
        return sum(row.count(player) for row in self.board) - \
               sum(row.count(opponent) for row in self.board)
    
    def count_pieces(self):
        # Hitung total bidak player 1 dan 2
        return (
            sum(row.count('1') for row in self.board),
            sum(row.count('2') for row in self.board)
        )
    
    def switch_player(self):
        # Ganti giliran pemain
        self.current_player = 2 if self.current_player == 1 else 1
    
    def get_move(self):
        # Jika player adalah AI, ambil langkah dari algoritma AI
        player = self.players[self.current_player - 1]
        if isinstance(player, AI_Player):
            return player.ask_move(self)
        return None



# ================================
# MODE HUMAN VS AI
# ================================
def play_human_vs_ai(difficulty):

    # Mapping tingkat kesulitan ke kedalaman search AI
    depths = {"1": 2, "2": 4, "3": 6}
    
    if difficulty not in depths:
        input("\n\t[!] Tingkat Kesulitan Tidak Valid [!]\n")
        return

    depth = depths[difficulty]
    
    ai_algo = Negamax(depth)  # AI menggunakan algoritma Negamax
    game = Othello([Human_Player(), AI_Player(ai_algo)])

    move_number = 1
    
    while not game.is_over():
        print(f"\n--- Player {game.current_player}'s turn ---")
        game.show()
        
        moves = game.possible_moves()
        
        if moves and moves[0] != "pass":
            # Jika pemain adalah manusia → minta input
            if isinstance(game.players[game.current_player - 1], Human_Player):
                print(f"Possible moves: {', '.join(moves)}")
                
                move = input(f"Player {game.current_player} what do you play ? ").strip().upper()
                
                # Validasi input
                while move not in moves:
                    print("Invalid move! Try again.")
                    print(f"Possible moves: {', '.join(moves)}")
                    move = input(f"Player {game.current_player} what do you play ? ").strip().upper()
            else:
                # Jika pemain adalah AI
                move = game.get_move()
                print(f"AI plays: {move}")
            
            # Tampilkan info langkah
            print(f"\nMove #{move_number}: Player {game.current_player} plays {move} :")
            game.make_move(move)
            move_number += 1

        else:
            print(f"Player {game.current_player} has no valid moves. Passing turn.")
        
        game.switch_player()
    
    # Game berakhir
    game.show()
    count1, count2 = game.count_pieces()

    print("\n--- GAME OVER ---")
    print(f"Score: Player 1: {count1} | Player 2: {count2}")

    # Menentukan pemenang
    if count1 > count2:
        print("Player 1 win!")
    elif count2 > count1:
        print("Player 2 win!")
    else:
        print("Draw!")


# MODE AI VS AI
def play_ai_vs_ai(difficulty):

    depths = {"1": 2, "2": 4, "3": 6}
    
    if difficulty not in depths:
        input("\n\t[!] Tinkat Kesulitan Tidak Valid [!]\n")
        return

    print("\n=== AI vs AI Simulation ===")
    print("Player 1 (1) using Negamax")
    print("Player 2 (2) using SSS")
    
    depth = depths[difficulty]
    
    ai1 = Negamax(depth)  # Player 1 menggunakan Negamax
    ai2 = SSS(depth)      # Player 2 menggunakan SSS
    
    game = Othello([AI_Player(ai1), AI_Player(ai2)])

    move_number = 1
    
    while not game.is_over():
        print(f"\n--- Player {game.current_player}'s turn ---")
        game.show()
        
        moves = game.possible_moves()
        
        if moves and moves[0] != "pass":
            move = game.get_move()
            print(f"\nMove #{move_number}: Player {game.current_player} plays {move} :")
            game.make_move(move)
            move_number += 1
            time.sleep(0.5)  # Delay supaya lebih enak dilihat
        else:
            print(f"Player {game.current_player} has no valid moves. Passing turn.")
        
        game.switch_player()
    
    game.show()
    count1, count2 = game.count_pieces()

    print("\n--- GAME OVER ---")
    print(f"Score: Player 1: {count1} | Player 2: {count2}")

    if count1 > count2:
        print("Player 1 win!")
    elif count2 > count1:
        print("Player 2 win!")
    else:
        print("Draw!")
