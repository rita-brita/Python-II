from tkinter import *

root = Tk()
root.title("Tic Tac Toe")
root.geometry("400x450")

btn = {
    "width": 5,
    "height": 2,
    "font": ("Arial", 28, "bold")
}

Button(root, text="", **btn).grid(row=0, column=0)
Button(root, text="", **btn).grid(row=0, column=1)
Button(root, text="", **btn).grid(row=0, column=2)

Button(root, text="", **btn).grid(row=1, column=0)
Button(root, text="", **btn).grid(row=1, column=1)
Button(root, text="", **btn).grid(row=1, column=2)

Button(root, text="", **btn).grid(row=2, column=0)
Button(root, text="", **btn).grid(row=2, column=1)
Button(root, text="", **btn).grid(row=2, column=2)

root.mainloop()