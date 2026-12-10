class WinChecker:
    """Détecte les combinaisons gagnantes sur le plateau de Puissance 4."""

    def __init__(self, board):
        """Initialise le vérificateur avec le plateau de jeu à analyser."""
        self.board = board

    def check_horizontal(self, piece):
        """Vérifie les alignements horizontaux de quatre jetons identiques."""
        for r in range(self.board.rows):
            for c in range(self.board.cols - 3):
                if all(self.board.grid[r][c + i] == piece for i in range(4)):
                    return True
        return False

    def check_vertical(self, piece):
        """Vérifie les alignements verticaux de quatre jetons identiques."""
        for r in range(self.board.rows - 3):
            for c in range(self.board.cols):
                if all(self.board.grid[r + i][c] == piece for i in range(4)):
                    return True
        return False

    def check_diagonal(self, piece):
        """Vérifie les alignements diagonaux descendants et montants de quatre jetons."""
        for r in range(self.board.rows - 3):
            for c in range(self.board.cols - 3):
                if all(self.board.grid[r + i][c + i] == piece for i in range(4)):
                    return True
        for r in range(3, self.board.rows):
            for c in range(self.board.cols - 3):
                if all(self.board.grid[r - i][c + i] == piece for i in range(4)):
                    return True
        return False

    def check_winner(self, player):
        """Détermine si le joueur passé en paramètre a remporté la partie."""
        piece = player.piece
        return (
            self.check_horizontal(piece)
            or self.check_vertical(piece)
            or self.check_diagonal(piece)
        )