from tkinter import *

root=Tk()
root.geometry("600x600")
root.config(bg="pink")
label=Label(root,text="TIC TAC TOE",width=20,fg="Black",bg="White",font=("Bookman Old Style",20,"bold"),padx=5,pady=5)
label.grid(row=0,column=0,padx=5,pady=5,columnspan=3)
btn_config={"width":5,"height":2,"bd":3,"font":("Arial",13,"bold"),"relief":RIDGE,"justify":CENTER,"bg":"White","fg":"black"}

current_player="X"
buttons=[]

def click(r,c):
    global current_player
    if buttons[r][c]["text"]=="":
        buttons[r][c]["text"]=current_player
        if winner():
            print(current_player," wins!")
            root.destroy()
            return
            
        if current_player=="X":
            current_player="O"
        else:
            current_player="X"


for i in range(3):
    row_buttons=[]
    for j in range(3):
        btn=Button(root,text="",**btn_config,command=lambda r=i,c=j:click(r,c))
        btn.grid(row=i+1,column=j,padx=5,pady=5)
        row_buttons.append(btn)
    buttons.append(row_buttons)

def winner():
    for i in range (3):
        if (buttons[i][0]["text"]==buttons[i][1]["text"]==buttons[i][2]["text"]!=""):
            return True
    for j in range (3):
        if (buttons[0][j]["text"]==buttons[1][j]["text"]==buttons[2][j]["text"]!=""):
            return True
    if (buttons[0][0]["text"]==buttons[1][1]["text"]==buttons[2][2]["text"]!=""):
            return True
    if (buttons[0][2]["text"]==buttons[1][1]["text"]==buttons[2][0]["text"]!=""):
            return True
    return False

root.mainloop()
        
        


