import tkinter as tk

root = tk.Tk()
root.title("Tic-Tac-Toe")

# Function to write X or O
turn = "X"

def click(button):
    global turn
    if button["text"] == "":
        button["text"] = turn
        if turn == "X":
            turn = "O"
        else:
            turn = "X"

# Create 3×3 buttons
for row in range(3):
    for col in range(3):
        b = tk.Button(root,
                      text="",
                      font=("Arial", 20),
                      width=5,
                      height=2)
        b.config(command=lambda btn=b: click(btn))
        b.grid(row=row, column=col)

root.mainloop()