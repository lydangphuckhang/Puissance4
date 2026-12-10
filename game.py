from board import Board
from player import Player
from win_checker import WinChecker


class Game:
    """Gère le déroulement complet d'une partie de Puissance 4."""

    def __init__(self, player1_name="Joueur 1", player2_name="Joueur 2"):
        """Initialise le plateau, les deux joueurs, le vérificateur et l'état de la partie."""
        self.board = Board()
        self.players = [
            Player(player1_name, "rouge"),
            Player(player2_name, "jaune"),
        ]
        self.current_player = self.players[0]
        self.win_checker = WinChecker(self.board)
        self.winner = None
        self.is_over = False

    def start(self):
        """Démarre la boucle principale de la partie en mode console."""
        while not self.is_over:
            self.board.display()
            try:
                col = int(
                    input(
                        f"Tour de {self.current_player.name} ({self.current_player.piece}), "
                        f"choisissez une colonne (0-{self.board.cols - 1}) : "
                    )
                )
            except ValueError:
                print("Entrée invalide. Veuillez saisir un numéro de colonne.")
                continue
            if not self.play_turn(col):
                print("Coup impossible. Choisissez une autre colonne.")
        self.board.display()
        if self.winner:
            print(f"Félicitations ! {self.winner.name} a gagné la partie !")
        else:
            print("Match nul ! Le plateau est plein.")

    def switch_player(self):
        """Passe le tour au joueur suivant."""
        if self.current_player == self.players[0]:
            self.current_player = self.players[1]
        else:
            self.current_player = self.players[0]

    def play_turn(self, col):
        """Gère un tour de jeu dans la colonne choisie et vérifie les conditions de fin."""
        if self.is_over or self.board.drop_piece(col, self.current_player) is None:
            return False
        if self.win_checker.check_winner(self.current_player):
            self.winner = self.current_player
            self.end_game()
        elif self.check_draw():
            self.end_game()
        else:
            self.switch_player()
        return True

    def check_draw(self):
        """Vérifie si la partie se termine sur un match nul."""
        return self.board.is_full() and self.winner is None

    def end_game(self):
        """Termine la partie en cours."""
        self.is_over = True