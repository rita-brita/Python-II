from tkinter import *

# Window
root = Tk()
root.title("Tic Tac Toe")
root.geometry("400x500")
root.configure(bg="#222")

# Title
title = Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 24, "bold"),
    bg="#222",
    fg="white"
)

title.grid(row=0, column=0, columnspan=3, pady=20)

# Frame for game board
'''root = Frame(root, bg="#222")
root.pack()'''

# Button style
btn = {
    "width": 5,
    "height": 2,
    "font": ("Arial", 28, "bold"),
    "bg": "#444",
    "fg": "white",
    "bd": 4
}
Button(root, text="", **btn).grid(row=1, column=0)
Button(root, text="", **btn).grid(row=1, column=1)
Button(root, text="", **btn).grid(row=1, column=2)

Button(root, text="", **btn).grid(row=2, column=0)
Button(root, text="", **btn).grid(row=2, column=1)
Button(root, text="", **btn).grid(row=2, column=2)

Button(root, text="", **btn).grid(row=3, column=0)
Button(root, text="", **btn).grid(row=3, column=1)
Button(root, text="", **btn).grid(row=3, column=2)


'''status = Label(
    root,
    text="Player X's Turn",
    font=("Arial", 18, "bold"),
    bg="#222",
    fg="lightgreen"
)

status.pack(pady=20)

# Restart button
restart = Button(
    root,
    text="Restart",
    width=10,
    height=1,
    font=("Arial", 16, "bold"),
    bg="orange",
    fg="white"
)

restart.pack(pady=10)'''

root.mainloop()