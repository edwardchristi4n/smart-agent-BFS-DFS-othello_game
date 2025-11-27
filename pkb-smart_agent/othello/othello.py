from easyAI import TwoPlayerGame, Human_Player, AI_Player, Negamax, SSS
import time
import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


class Othello(TwoPlayerGame):
    """
    Implementasi Game Othello dengan size 8x8
    Player 1: simbol '1'
    Player 2: simbol '2'
    Empty: simbol '.'
    """
    
    def __init__(self, players, board=None): #Inisialisasi game
        self.players = players 
        self.board = board if board else [['.' for _ in range(8)] for _ in range(8)] # Buat papan 8x8 kosong
        
        # Setup posisi awal
        if board is None: #Pengambilan index di tengah papan 
            self.board[3][3] = '2' 
            self.board[3][4] = '1'
            self.board[4][3] = '1'
            self.board[4][4] = '2'
        
        self.current_player = 1  # Player 1 mulai
    
    def possible_moves(self):
        """Mengembalikan list semua gerakan yang valid untuk pemain saat ini"""
        moves = [] # List untuk menyimpan gerakan valid
        for row in range(8): # Iterasi baris
            for col in range(8): # Iterasi kolom
                if self.is_valid_move(row, col):
                    # Format: huruf = baris (A-H), angka = kolom (1-8)
                    # Contoh: D3 = baris D (index 3), kolom 3
                    moves.append(f"{chr(65 + row)}{col + 1}") #Menambahkan gerakan valid ke list

                    #ASCII 65 adalah A begitu seterusnya sampai iterasi ke 8(H)
                    #Kolom ditambah 1 karena index dimulai dari 0   
        
        # Jika tidak ada gerakan valid, return list dengan "pass" untuk compatibility dengan easyAI
        if not moves:
            return ["pass"]
        return moves
    
    def is_valid_move(self, row, col): #Fungsi pengecekan gerakan valid
        """Cek apakah gerakan valid"""
        if self.board[row][col] != '.': #Jika posisi sudah terisi player 1 atau 2
            return False
        
        opponent = '2' if self.current_player == 1 else '1' #Menentukan lawan
        player = str(self.current_player) #Menentukan pemain saat ini 
        
        # Cek 8 arah termasuk diagonal
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), 
                     (0, 1), (1, -1), (1, 0), (1, 1)]
        
        for dr, dc in directions: #Iterasi setiap arah 
            r, c = row + dr, col + dc #Posisi awal di arah tertentu
            found_opponent = False #Flag atau penanda untuk menemukan bidak lawan
            
            while 0 <= r < 8 and 0 <= c < 8: #Selama masih dalam batas papan
                if self.board[r][c] == '.': #Jika menemukan kotak kosong
                    break #Gerakan tidak valid di arah ini
                elif self.board[r][c] == opponent: #Jika bertemu bidak lawan
                    found_opponent = True #Tandai bahwa bidak lawan ditemukan
                elif self.board[r][c] == player: #Jika bertemu bidak pemain saat ini 
                    if found_opponent: #Jika sebelumnya sudah menemukan bidak lawan
                        return True
                    break
                r += dr #Lanjut ke posisi berikutnya di arah yang sama
                c += dc #Lanjut ke posisi berikutnya di arah yang sama
        
        return False
    
    def make_move(self, move):
        """Eksekusi gerakan"""
        
        if move == "pass": #Jika pemain memilih pass
            return
        
        # Format input: huruf = baris (A-H), angka = kolom (1-8)
        row = ord(move[0]) - 65  # Ambil index ke 0 dan ubah menjadi value index : A=0, B=1, ..., H=7
        col = int(move[1:]) - 1  # Ambil angka dari input user dan di - 1 agar menjadi value index: 1=0, 2=1, ..., 8=7
        
        self.board[row][col] = str(self.current_player) # Tempatkan bidak pemain saat ini di posisi yang dipilih
        self.flip_pieces(row, col) # Balik bidak lawan yang terhimpit
    
    def flip_pieces(self, row, col): #Fungsi untuk membalik bidak lawan
        """Balik bidak lawan yang terkepung"""
        opponent = '2' if self.current_player == 1 else '1' #Menentukan lawan
        player = str(self.current_player) #Menentukan pemain saat ini 
        
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), # 8 Arah termasuk diagonal
                     (0, 1), (1, -1), (1, 0), (1, 1)]
        
        for dr, dc in directions: #Iterasi tiap arah 
            pieces_to_flip = [] #List menyimpan posisi bidak lawan yang akan dibalik
            r, c = row + dr, col + dc #Posisi awal di arah tertentu
            
            while 0 <= r < 8 and 0 <= c < 8: #Selama masih dalam batas papan
                if self.board[r][c] == '.':
                    break
                elif self.board[r][c] == opponent: #Jika Bertemu Bidak lawan
                    pieces_to_flip.append((r, c)) #Simpan posisi bidak lawan untuk dibalik
                elif self.board[r][c] == player: #Jika bertemu bidak pemain saat ini
                    for flip_r, flip_c in pieces_to_flip: #Balik bidak lawan yang terhimpit
                        self.board[flip_r][flip_c] = player #Ubah bidak lawan menjadi bidak pemain saat ini
                    break
                r += dr
                c += dc
    
    def show(self):
        """Tampilkan papan permainan"""
        print("\n  1 2 3 4 5 6 7 8")
        for i, row in enumerate(self.board):
            print(f"{chr(65 + i)} {' '.join(row)}")
        print()
    
    def lose(self):
        """Cek apakah pemain saat ini kalah (tidak digunakan di Othello)"""
        return False
    
    def is_over(self):
        """Cek apakah game selesai"""
        # Game selesai jika papan penuh
        if '.' not in [cell for row in self.board for cell in row]:
            return True
        
        # Cek apakah current player punya gerakan (selain "pass")
        current_moves = self.possible_moves()
        current_has_moves = len(current_moves) > 0 and current_moves[0] != "pass"
        
        # Cek apakah lawan punya gerakan
        original_player = self.current_player
        self.current_player = 2 if self.current_player == 1 else 1
        opponent_moves = self.possible_moves()
        opponent_has_moves = len(opponent_moves) > 0 and opponent_moves[0] != "pass"
        self.current_player = original_player
        
        # Game selesai jika kedua pemain tidak punya gerakan
        return not current_has_moves and not opponent_has_moves
    
    def scoring(self):
        """Hitung skor untuk AI (positif = bagus untuk current player)"""
        player = str(self.current_player)
        opponent = '2' if self.current_player == 1 else '1'
        
        player_count = sum(row.count(player) for row in self.board)
        opponent_count = sum(row.count(opponent) for row in self.board)
        
        return player_count - opponent_count
    
    def count_pieces(self):
        """Hitung jumlah bidak tiap pemain"""
        count1 = sum(row.count('1') for row in self.board)
        count2 = sum(row.count('2') for row in self.board)
        return count1, count2
    
    def switch_player(self):
        """Ganti giliran pemain"""
        self.current_player = 2 if self.current_player == 1 else 1
    
    def get_move(self):
        """Dapatkan gerakan dari pemain saat ini (untuk AI)"""
        player = self.players[self.current_player - 1]
        if isinstance(player, AI_Player):
            move = player.ask_move(self)
            return move
        return None


def play_human_vs_ai(difficulty):
    """Mode Human vs AI"""
    print("\n\t=== Human (You) vs AI ===")
    print("\n\tYou are Player 1 (1)")
    print("\n\tAI is Player 2 (2)")
    
    # Tentukan depth berdasarkan difficulty
    depths = {"1": 2, "2": 4, "3": 6}
    depth = depths.get(difficulty, 4)
    
    ai_algo = Negamax(depth)
    game = Othello([Human_Player(), AI_Player(ai_algo)])
    
    # Game loop manual dengan handling pass turn
    while not game.is_over():
        print(f"\n--- Player {game.current_player}'s turn ---")
        game.show()
        
        moves = game.possible_moves()
        
        # Cek apakah gerakan valid tersedia (bukan "pass")
        if moves and moves[0] != "pass":
            if isinstance(game.players[game.current_player - 1], Human_Player):
                print(f"Possible moves: {', '.join(moves)}")
                move = input(f"Player {game.current_player}, enter your move: ").strip().upper()
                while move not in moves:
                    print("Invalid move! Try again.")
                    print(f"Possible moves: {', '.join(moves)}")
                    move = input(f"Player {game.current_player}, enter your move: ").strip().upper()
            else:
                move = game.get_move()
                print(f"AI plays: {move}")
            
            game.make_move(move)
        else:
            print(f"Player {game.current_player} has no valid moves. Passing turn.")
        
        game.switch_player()
    
    # Tampilkan hasil
    game.show()
    count1, count2 = game.count_pieces()
    print(f"\n\t=== Game Over ===")
    print(f"\n\tPlayer 1 (You): {count1} pieces")
    print(f"\n\tPlayer 2 (AI): {count2} pieces")
    
    if count1 > count2:
        print("\n\tYou Win! 🎉")
    elif count2 > count1:
        print("\n\tAI Wins!")
    else:
        print("\n\tDraw!")


def play_ai_vs_ai(difficulty):
    """Mode AI vs AI (Simulasi)"""
    print("\n=== AI vs AI Simulation ===")
    print("Player 1 (1) using Negamax")
    print("Player 2 (2) using SSS")
    
    # Tentukan depth berdasarkan difficulty
    depths = {"1": 2, "2": 4, "3": 6}
    depth = depths.get(difficulty, 4)
    
    ai1 = Negamax(depth)
    ai2 = SSS(depth)
    
    game = Othello([AI_Player(ai1), AI_Player(ai2)])
    
    # Mainkan game dengan delay untuk visualisasi
    while not game.is_over():
        print(f"\n--- Player {game.current_player}'s turn ---")
        game.show()
        
        moves = game.possible_moves()
        
        # Cek apakah gerakan valid tersedia (bukan "pass")
        if moves and moves[0] != "pass":
            move = game.get_move()
            print(f"Player {game.current_player} plays {move}")
            game.make_move(move)
            time.sleep(0.5)  # Delay untuk visualisasi
        else:
            print(f"Player {game.current_player} has no valid moves. Passing turn.")
        
        game.switch_player()
    
    # Tampilkan hasil akhir
    game.show()
    count1, count2 = game.count_pieces()
    print(f"\n\t=== Game Over ===")
    print(f"\n\tPlayer 1 (Negamax): {count1} pieces")
    print(f"\n\tPlayer 2 (SSS): {count2} pieces")
    
    if count1 > count2:
        print("\n\tPlayer 1 (Negamax) Wins!")
    elif count2 > count1:
        print("\n\tPlayer 2 (SSS) Wins!")
    else:
        print("\n\tDraw!")

