from tkinter import *
from tkinter.ttk import *

master = Tk()
master.geometry("500x600")
master.config(background= 'red')
master.title('Order Here')

l1 = Label(master, text = "Email").place(x=40, y=60)
el = Entry(master).place(x=120, y=60)

l2 = Label(master, text = "Password").place(x=40, y= 120)
el = Entry(master).place(x=120, y=120)

l3 = Label(master, text = "What food would you like: Chicken Sandwhich,BLT, Veg Sandwhich, or none?").place(x=40, y= 200)
e3 = Entry(master).place(x=40, y=230)
s1 = Spinbox(master, from_= 0, to= 10).place(x= 230, y=230)

l4 = Label(master, text = "What drink would you like: Coke, Fanta, Water, Orange Juice, or None?").place(x=40, y=300)
e4 = Entry(master).place(x=40, y=330)
s2 = Spinbox(master, from_= 0, to= 10).place(x= 230, y=330)

l5 = Label(master, text = "What desert would you like: Ice cream, Popsicle, Chocolate Cake, or none?").place(x=40, y=400)
e5 = Entry(master).place(x=40, y=430)
s3 = Spinbox(master, from_= 0, to= 10).place(x= 230, y=430)

b1 = Button(master, text= "Submit Order").place(x=160, y=500)

mainloop()