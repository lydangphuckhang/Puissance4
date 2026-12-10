import tkinter as tk
from gui import GameGUI


def main():
    """Lance l'application Puissance 4 avec l'interface graphique Tkinter."""
    root = tk.Tk()
    GameGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()