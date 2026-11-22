from tkinter import*
import random
from tkinter.ttk import*
#It will retreive your system time
from time import strftime

root=Tk()
root.title('Clock')
root.geometry('900x300')

def time():
    string=strftime('%H: %M: %S %p %b %a')
    lbl.config(text=string)
    lbl.after(1000,time)#calling time function after every 1,000 miliseconds

lbl=Label(root,font=('calibri',90,'bold'),background='blue',foreground='pink')
lbl.pack(anchor='center')
time()






root.mainloop()
