from tkinter import *
import tkinter as tk
from tkinter import messagebox

root = Tk()
root.title("Tic Tac Toe")
root.geometry("500x500")
root.configure(bg="white")

title = Label(
root,
text="TIC TAC TOE",
font=("Arial", 24, "bold"),
bg="grey",
fg="white"
)
title.grid(row=0, column=0, columnspan=3, pady=20)

btn_config = {
"width": 5,
"height": 2,
"font": ("Arial", 28, "bold"),
"bg": "grey",
"fg": "white",
"bd": 4
}

current_player = "X"
buttons = []

def button_click(r, c):
    global current_player

    if buttons[r][c]["text"] == "":  
            buttons[r][c]["text"] = current_player  

            if winner():  
                    print(current_player, "wins!")  
                    root.destroy()  
            if current_player == "X":  
                    current_player = "O"  
            else:  
                    current_player = "X"

for i in range(3):
    row_buttons = []

    for j in range(3):  
            btn = Button(root,text="",**btn_config,command=lambda r=i, c=j: button_click(r, c))  
            btn.grid(row=i + 1, column=j, padx=5, pady=5)  
            row_buttons.append(btn)  

    buttons.append(row_buttons)

def winner():
    for i in range(3):
        if (buttons[i][0]["text"]==buttons[i][1]["text"]==buttons[i][2]["text"]!=""):
            return True
    for j in range(3):
        if (buttons[0][j]["text"]==buttons[1][j]["text"]==buttons[2][j]["text"]!=""):
            return True

        if (buttons[0][0]["text"]==buttons[1][1]["text"]==buttons[2][2]["text"]!=""):  
            return True  

        if (buttons[0][2]["text"]==buttons[1][1]["text"]==buttons[2][0]["text"]!=""):  
            return True  
    return False

root.mainloop()