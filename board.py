class Board:
    """Représente et gère le plateau de jeu du Puissance 4."""

    def __init__(self, rows=6, cols=7):
        """Initialise un plateau vide avec le nombre de lignes et de colonnes défini."""
        self.rows = rows
        self.cols = cols
        self.grid = [[None for _ in range(self.cols)] for _ in range(self.rows)]

    def display(self):
        """Affiche l'état actuel du plateau dans la console."""
        for row in self.grid:
            print("| " + " | ".join(cell[0].upper() if cell else "." for cell in row) + " |")
        print("  " + "   ".join(str(col) for col in range(self.cols)))

    def drop_piece(self, col, player):
        """Place le jeton du joueur dans la colonne indiquée et retourne la ligne occupée."""
        if col < 0 or col >= self.cols or self.is_column_full(col):
            return None
        for row in range(self.rows - 1, -1, -1):
            if self.grid[row][col] is None:
                self.grid[row][col] = player.piece
                return row
        return None

    def is_column_full(self, col):
        """Vérifie si la colonne spécifiée est pleine ou invalide."""
        if col < 0 or col >= self.cols:
            return True
        return self.grid[0][col] is not None

    def is_full(self):
        """Vérifie si l'ensemble du plateau est rempli."""
        return all(self.is_column_full(col) for col in range(self.cols))