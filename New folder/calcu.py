from tkinter import*

root=Tk()
root.title("Calculator")

root.geometry('600x600')
root.config(bg="white")

entry=Entry(root,width=20,bg="grey",fg="white",bd=5,relief=RAISED,justify=RIGHT,font=("Arial",20,"bold"))
entry.grid(row=0,column=0,columnspan=4,pady=10)
expression=""

def click(num):
    global expression
    expression=expression+str(num)
    entry.delete(0,END)
    entry.insert(END,expression)
    
def clear():
    global expression
    expression=""
    entry.delete(0,END)

def equal():
    global expression
    try:
        result=str(eval(expression))
        entry.delete(0,END)
        entry.insert(END,result)
        expression=result
    except:
        expression="" 
        entry.delete(0,END)
        entry.insert(END,"Error")


btn={"width":5,"height":2,"bd":3,"font":("Arial",13,"bold"),"relief":RIDGE,"justify":CENTER,"bg":"White","fg":"black"}

Button(root,text="7",**btn,command=lambda:click("7")).grid(row=1,column=0)

Button(root,text="8",**btn,command=lambda:click("8")).grid(row=1,column=1)

Button(root,text="9",**btn,command=lambda:click("9")).grid(row=1,column=2)

Button(root,text="/",**btn,command=lambda:click("/")).grid(row=1,column=3)


Button(root,text="4",**btn,command=lambda:click("4")).grid(row=2,column=0)
Button(root,text="5",**btn,command=lambda:click("5")).grid(row=2,column=1)

Button(root,text="6",**btn,command=lambda:click("6")).grid(row=2,column=2)

Button(root,text="*",**btn,command=lambda:click("*")).grid(row=2,column=3)



Button(root,text="1",**btn,command=lambda:click("1")).grid(row=3,column=0)

Button(root,text="2",**btn,command=lambda:click("2")).grid(row=3,column=1)

Button(root,text="3",**btn,command=lambda:click("3")).grid(row=3,column=2)

Button(root,text="-",**btn,command=lambda:click("-")).grid(row=3,column=3)



Button(root,text="0",**btn,command=lambda:click("0")).grid(row=4,column=0)

Button(root,text="CLEAR",**btn,command=clear).grid(row=4,column=1)

Button(root,text="+",**btn,command=lambda:click("+")).grid(row=4,column=2)

Button(root,text="=",**btn,command=equal).grid(row=4,column=3)

root.mainloop()







