from tkinter import *
from tkinter.ttk import *
import datetime
import platform
try:
        import winsound
        type='windows'
except:
        import os
        type='other'
window = Tk()
window.title("Cosmic-Clock")
window.geometry('325x135')

def clock():
        date_time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S/%p")
        date,time1 = date_time.split()
        time2,time3 = time1.split('/')
        hour,minutes,seconds =  time2.split(':')
        if int(hour) > 11 and int(hour) < 24:
                time = str(int(hour) - 12) + ':' + minutes + ':' + seconds + ' ' + time3
        else:
                time = time2 + ' ' + time3
        time_label.config(text = time)
        date_label.config(text= date)
        time_label.after(1000, clock)


time_label = Label(font = 'JuiceITC 40 bold', foreground = 'blue', background = 'cyan')
time_label.pack(anchor='center')
date_label = Label(font = 'JuiceITC 40 bold', foreground = 'blue', background = 'cyan')
date_label.pack(anchor='s')

clock()
window.mainloop()

