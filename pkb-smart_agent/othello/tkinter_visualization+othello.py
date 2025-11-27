import tkinter as tk
from tkinter import messagebox


class OthelloGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Othello Game (Tkinter Version)")
        self.root.resizable(False, False)

        # Colors
        self.bg_color = "#137547"
        self.p1_color = "white"
        self.p2_color = "black"

        # Game state
        self.current_player = "1"
        self.board = [['.' for _ in range(8)] for _ in range(8)]

        # Default starting positions
        self.board[3][3] = "2"
        self.board[3][4] = "1"
        self.board[4][3] = "1"
        self.board[4][4] = "2"

        # Canvas
        self.cell_size = 70
        self.canvas = tk.Canvas(
            root, width=self.cell_size * 8, height=self.cell_size * 8, bg=self.bg_color
        )
        self.canvas.pack()

        # Draw grid
        self.draw_board()

        # Events
        self.canvas.bind("<Button-1>", self.on_click)

    # =========================
    # Board Drawing
    # =========================
    def draw_board(self):
        self.canvas.delete("all")

        # Draw grid
        for i in range(9):
            self.canvas.create_line(0, i * self.cell_size, 8 * self.cell_size, i * self.cell_size, width=2)
            self.canvas.create_line(i * self.cell_size, 0, i * self.cell_size, 8 * self.cell_size, width=2)

        # Draw pieces
        for r in range(8):
            for c in range(8):
                if self.board[r][c] == "1":
                    self.draw_piece(r, c, self.p1_color)
                elif self.board[r][c] == "2":
                    self.draw_piece(r, c, self.p2_color)

    def draw_piece(self, row, col, color):
        x1 = col * self.cell_size + 10
        y1 = row * self.cell_size + 10
        x2 = (col + 1) * self.cell_size - 10
        y2 = (row + 1) * self.cell_size - 10
        self.canvas.create_oval(x1, y1, x2, y2, fill=color)

    # =========================
    # Game Logic
    # =========================
    def on_click(self, event):
        col = event.x // self.cell_size
        row = event.y // self.cell_size

        if not (0 <= row < 8 and 0 <= col < 8):
            return

        if self.board[row][col] != '.':
            return

        if not self.is_valid_move(row, col, self.current_player):
            messagebox.showinfo("Invalid Move", "That move is not valid.")
            return

        # Place the piece
        self.board[row][col] = self.current_player
        self.flip_pieces(row, col, self.current_player)

        # Switch turn
        self.current_player = "2" if self.current_player == "1" else "1"

        # Check game over
        if self.is_game_over():
            self.show_game_over()

        self.draw_board()

    # =========================
    # Move Validation
    # =========================
    def is_valid_move(self, row, col, player):
        opponent = "2" if player == "1" else "1"

        if self.board[row][col] != '.':
            return False

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 1),
            (1, -1), (1, 0), (1, 1)
        ]

        for dr, dc in directions:
            r, c = row + dr, col + dc
            found_opponent = False

            while 0 <= r < 8 and 0 <= c < 8:
                if self.board[r][c] == '.':
                    break
                elif self.board[r][c] == opponent:
                    found_opponent = True
                elif self.board[r][c] == player:
                    if found_opponent:
                        return True
                    break
                r += dr
                c += dc

        return False

    # =========================
    # Flip Logic
    # =========================
    def flip_pieces(self, row, col, player):
        opponent = "2" if player == "1" else "1"

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 1),
            (1, -1), (1, 0), (1, 1)
        ]

        for dr, dc in directions:
            pieces_to_flip = []
            r, c = row + dr, col + dc

            while 0 <= r < 8 and 0 <= c < 8:
                if self.board[r][c] == '.':
                    break
                elif self.board[r][c] == opponent:
                    pieces_to_flip.append((r, c))
                elif self.board[r][c] == player:
                    for rr, cc in pieces_to_flip:
                        self.board[rr][cc] = player
                    break
                r += dr
                c += dc

    # =========================
    # End Game
    # =========================
    def is_game_over(self):
        # Board full
        if all(self.board[r][c] != '.' for r in range(8) for c in range(8)):
            return True

        # Check if either player has moves
        for player in ("1", "2"):
            if any(self.is_valid_move(r, c, player) for r in range(8) for c in range(8)):
                return False

        return True

    def show_game_over(self):
        p1 = sum(row.count("1") for row in self.board)
        p2 = sum(row.count("2") for row in self.board)

        winner = (
            "Player 1 (White) Wins!"
            if p1 > p2 else
            "Player 2 (Black) Wins!"
            if p2 > p1 else
            "Draw!"
        )

        messagebox.showinfo(
            "Game Over",
            f"Othello Finished!\n\nWhite (1): {p1}\nBlack (2): {p2}\n\n{winner}"
        )


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    root = tk.Tk()
    app = OthelloGUI(root)
    root.mainloop()
