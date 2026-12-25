from tkinter import *

# Window
root = Tk()
root.title("Calculator")
root.geometry("600x600")
root.configure(bg="white")

# Entry box
entry = Entry(
    root,
    width=18,
    font=("Arial", 24, "bold"),
    bd=8,
    relief=RIDGE,
    justify=RIGHT
)

entry.grid(row=0, column=0, columnspan=4, pady=15)

# Button style
btn = {
    "width": 5,
    "height": 2,
    "font": ("Arial", 16, "bold"),
    "bg": "#444",
    "fg": "white",
    "bd": 2
}

# Row 1
Button(root, text="7", **btn).grid(row=1, column=0)
Button(root, text="8", **btn).grid(row=1, column=1)
Button(root, text="9", **btn).grid(row=1, column=2)
Button(root, text="/", **btn).grid(row=1, column=3)

# Row 2
Button(root, text="4", **btn).grid(row=2, column=0)
Button(root, text="5", **btn).grid(row=2, column=1)
Button(root, text="6", **btn).grid(row=2, column=2)
Button(root, text="*", **btn).grid(row=2, column=3)

# Row 3
Button(root, text="1", **btn).grid(row=3, column=0)
Button(root, text="2", **btn).grid(row=3, column=1)
Button(root, text="3", **btn).grid(row=3, column=2)
Button(root, text="-", **btn).grid(row=3, column=3)

# Row 4
Button(root, text="0", **btn).grid(row=4, column=0)

Button(
    root,
    text="C",
    width=5,
    height=2,
    font=("Arial", 16, "bold"),
    bg="red",
    fg="white"
).grid(row=4, column=1)

Button(
    root,
    text="=",
    width=5,
    height=2,
    font=("Arial", 16, "bold"),
    bg="green",
    fg="white"
).grid(row=4, column=2)

Button(root, text="+", **btn).grid(row=4, column=3)

root.mainloop()