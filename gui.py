import tkinter as tk
from tkinter import messagebox
from game import Game


class GameGUI:
    """Interface graphique Tkinter pour le jeu Puissance 4."""

    def __init__(self, root):
        """Crée la fenêtre Tkinter, le canvas du plateau et les boutons de contrôle."""
        self.root = root
        self.root.title("Puissance 4")
        self.cell_size = 80
        self.colors = {"rouge": "#E53935", "jaune": "#FDD835"}
        self.game = Game()

        self.status_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"))
        self.status_label.pack(pady=10)

        width = self.game.board.cols * self.cell_size
        height = self.game.board.rows * self.cell_size
        self.canvas = tk.Canvas(self.root, width=width, height=height, bg="#1565C0")
        self.canvas.pack(padx=10, pady=5)
        self.canvas.bind("<Button-1>", self.handle_click)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Rejouer", command=self.restart_game, width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Quitter", command=self.root.quit, width=12).pack(side=tk.LEFT, padx=5)

        self.update_status()
        self.draw_board()

    def draw_board(self):
        """Affiche le plateau et dessine tous les jetons dans le canvas."""
        self.canvas.delete("all")
        margin = 8
        for r in range(self.game.board.rows):
            for c in range(self.game.board.cols):
                x1 = c * self.cell_size + margin
                y1 = r * self.cell_size + margin
                x2 = (c + 1) * self.cell_size - margin
                y2 = (r + 1) * self.cell_size - margin
                piece = self.game.board.grid[r][c]
                fill_color = self.colors.get(piece, "#FFFFFF")
                self.canvas.create_oval(x1, y1, x2, y2, fill=fill_color, outline="#0D47A1", width=2)

    def handle_click(self, event):
        """Gère le clic de souris pour déposer un jeton dans la colonne sélectionnée."""
        if self.game.is_over:
            return
        col = event.x // self.cell_size
        if self.game.play_turn(col):
            self.draw_board()
            self.update_status()
            self.show_end_message()

    def update_status(self):
        """Met à jour le message indiquant le tour actuel ou le résultat final."""
        if self.game.winner:
            self.status_label.config(text=f"Victoire de {self.game.winner.name} ({self.game.winner.piece}) !")
        elif self.game.is_over:
            self.status_label.config(text="Match nul !")
        else:
            player = self.game.current_player
            self.status_label.config(text=f"Tour de {player.name} ({player.piece})")

    def show_end_message(self):
        """Affiche une fenêtre d'information lors d'une victoire ou d'un match nul."""
        if self.game.winner:
            messagebox.showinfo("Fin de partie", f"Félicitations ! {self.game.winner.name} a gagné !")
        elif self.game.is_over:
            messagebox.showinfo("Fin de partie", "Match nul ! Le plateau est rempli.")

    def restart_game(self):
        """Réinitialise la partie et actualise l'affichage du plateau."""
        self.game = Game()
        self.update_status()
        self.draw_board()