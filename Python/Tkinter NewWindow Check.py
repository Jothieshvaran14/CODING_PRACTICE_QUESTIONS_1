from tkinter import *
 
def NewWindow():
    window = Toplevel()
    window.geometry('150x150')
    newlabel = Label(window, text = "New Window")
    newlabel.pack()
 
 
root = Tk()
root.geometry('200x200')
 
myframe = Frame(root)
myframe.pack()
 
mybutton = Button(myframe, text = "New Window", command = NewWindow)
mybutton.pack(pady = 10)
 
root.mainloop()
