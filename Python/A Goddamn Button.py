from tkinter import *
  
r = Tk()
r.geometry("250x50")

frame = Frame(r)
frame.pack()
  
topframe = Frame(r)
topframe.pack(side=TOP)

label = Label(topframe, text = "Click On It!")
label.pack()
  
button1 = Button(topframe, text = "I am Stupid")
button1.pack(padx = 3, pady = 3)
  
r.title("A Goddamn Button")
r.mainloop()
