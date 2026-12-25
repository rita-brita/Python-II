from tkinter import *

root = Tk()
root.title("Calculator")
root.resizable(False, False)

e1 = Entry(root, width=21, font=('Arial', 20), borderwidth=5)
e1.grid(row=0, column=0, columnspan=5, padx=20, pady=10)


# Function to insert numbers/operators
def click(value):
    current = e1.get()
    e1.delete(0, END)
    e1.insert(0, current + str(value))


# Function to clear display
def clear():
    e1.delete(0, END)


# Function to delete one character
def backspace():
    current = e1.get()
    e1.delete(0, END)
    e1.insert(0, current[:-1])


# Function to calculate result
def equal():
    try:
        expression = e1.get().replace("^", "**").replace("x", "*")
        result = eval(expression)

        e1.delete(0, END)
        e1.insert(0, result)

    except:
        e1.delete(0, END)
        e1.insert(0, "Error")




Button(root, width=17, height=3, text="AC",bg='red',
       command=clear).grid(row=1, column=0, columnspan=2, padx=5, pady=5)

Button(root, width=7, height=3, text="^",bg='light blue',
       command=lambda: click("^")).grid(row=1, column=2, padx=5, pady=5)

Button(root, width=7, height=3, text="/",bg='light blue',
       command=lambda: click("/")).grid(row=1, column=3, padx=5, pady=5)

Button(root, width=7, height=3, text="%",bg='light yellow',
        command=lambda: click("%")).grid(row=1, column=4, padx=5, pady=5)




Button(root, width=7, height=3, text="7",bg='pink',

       command=lambda: click(7)).grid(row=2, column=0, padx=5, pady=5)

Button(root, width=7, height=3, text="8",bg='pink',

       command=lambda: click(8)).grid(row=2, column=1, padx=5, pady=5)

Button(root, width=7, height=3, text="9",bg='pink',

       command=lambda: click(9)).grid(row=2, column=2, padx=5, pady=5)

Button(root, width=7, height=3, text="x",bg='light yellow',
       command=lambda: click("x")).grid(row=2, column=3, padx=5, pady=5)

Button(root, width=7, height=3, text="(",bg='light yellow',
       command=lambda: click("(")).grid(row=2, column=4, padx=5, pady=5)


Button(root, width=7, height=3, text="4",bg='pink',

       command=lambda: click(4)).grid(row=3, column=0, padx=5, pady=5)

Button(root, width=7, height=3, text="5",bg='pink',

       command=lambda: click(5)).grid(row=3, column=1, padx=5, pady=5)

Button(root, width=7, height=3, text="6",bg='pink',

       command=lambda: click(6)).grid(row=3, column=2, padx=5, pady=5)

Button(root, width=7, height=3, text="-",bg='light yellow',
       command=lambda: click("-")).grid(row=3, column=3, padx=5, pady=5)

Button(root, width=7, height=3, text=")",bg='light yellow',
       command=lambda: click(")")).grid(row=3, column=4, padx=5, pady=5)




Button(root, width=7, height=3, text="1",bg='pink',
       command=lambda: click(1)).grid(row=4, column=0, padx=5, pady=5)

Button(root, width=7, height=3, text="2",bg='pink',

       command=lambda: click(2)).grid(row=4, column=1, padx=5, pady=5)

Button(root, width=7, height=3, text="3",bg='pink',

       command=lambda: click(3)).grid(row=4, column=2, padx=5, pady=5)

Button(root, width=7, height=3, text="+",bg='light yellow',
       command=lambda: click("+")).grid(row=4, column=3, padx=5, pady=5)

Button(root, width=7, height=7, text="=",bg='teal',
       command=equal).grid(row=4, column=4, rowspan=2, padx=5, pady=5)



Button(root, width=17, height=3, text="0",bg='pink',

       command=lambda: click(0)).grid(row=5, column=0, columnspan=2, padx=5, pady=5)

Button(root, width=7, height=3, text=".",bg='light green',
       command=lambda: click(".")).grid(row=5, column=2, padx=5, pady=5)

Button(root, width=7, height=3, text="C",bg='violet',
       command=backspace).grid(row=5, column=3, padx=5, pady=5)


root.mainloop()