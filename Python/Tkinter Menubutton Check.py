from tkinter import *
root = Tk()
root.geometry("125x25")
menubutton = Menubutton(root, text = "Your Dumbness LvL", width = 35)
menubutton.grid()
menubutton.menu = Menu(menubutton)
menubutton["menu"]=menubutton.menu
menubutton.menu.add_checkbutton(label = "High", variable=IntVar())
menubutton.menu.add_checkbutton(label = "Medium", variable = IntVar())
menubutton.menu.add_checkbutton(label = "Low", variable = IntVar())
menubutton.pack()
root.mainloop()
