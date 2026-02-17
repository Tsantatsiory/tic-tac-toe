import tkinter as tk
from tkinter import messagebox

# Création de la fenêtre principale
root = tk.Tk()
root.title("Tic Tac Toe")
root.resizable(False, False)

# Variables globales
current_player = "X"
board = [""] * 9
buttons = []

# Fonction pour vérifier le gagnant
def check_winner():
    winning_combinations = [
        (0,1,2), (3,4,5), (6,7,8),  # lignes
        (0,3,6), (1,4,7), (2,5,8),  # colonnes
        (0,4,8), (2,4,6)            # diagonales
    ]
    
    for combo in winning_combinations:
        a, b, c = combo
        if board[a] == board[b] == board[c] != "":
            return board[a]
    
    if "" not in board:
        return "Draw"
    
    return None

# Fonction appelée quand on clique sur un bouton
def button_click(index):
    global current_player
    
    if board[index] == "":
        board[index] = current_player
        buttons[index].config(text=current_player)
        
        winner = check_winner()
        
        if winner:
            if winner == "Draw":
                messagebox.showinfo("Match nul", "Match nul ! 🤝")
            else:
                messagebox.showinfo("Gagnant", f"Le joueur {winner} a gagné ! 🎉")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"

# Fonction pour réinitialiser le jeu
def reset_game():
    global board, current_player
    board = [""] * 9
    current_player = "X"
    
    for button in buttons:
        button.config(text="")

# Création des boutons (grille 3x3)
for i in range(9):
    button = tk.Button(
        root,
        text="",
        font=("Arial", 40),
        width=5,
        height=2,
        bg="#1A1A1A",
        fg="white",
        activebackground="#272727",
        bd=1,
        relief="ridge",
        command=lambda i=i: button_click(i)
    )
    button.grid(row=i//3, column=i%3)
    buttons.append(button)

# Lancer l'application
root.mainloop()
