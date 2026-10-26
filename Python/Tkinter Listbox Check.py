from tkinter import * 
   
root = Tk()
root.geometry("200x220")
frame = Frame(root)
frame.pack()
 
label = Label(root,text = "Things To Do!")  
label.pack()  
   
listbox = Listbox(root)  
   
listbox.insert(1,"Study")  
listbox.insert(2, "Game")  
listbox.insert(3, "Code")    
   
listbox.pack()  
root.mainloop()
