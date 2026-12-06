from tkinter import *
from tkinter import messagebox
import time


root=Tk()
root.geometry('350x250')
root.title('Time counter')
root.config(background='purple')

#Declaration of variables
hour=StringVar()
minute=StringVar()
second=StringVar()

#setting the default value as zero
hour.set("00")
minute.set("00")
second.set("00")

hourEntry=Entry(root,width=4,
                font=("Arial",18,"italic"),textvariable=hour)
secondEntry=Entry(root,width=4,
                  font=("Arial",18,"bold"),textvariable=second)
minuteEntry=Entry(root,width=4,
                  font=("Arial",18,""),textvariable=minute)

hourEntry.place(x=40,y=60)
minuteEntry.place(x=140,y=60)
secondEntry.place(x=240,y=60)

def Submit():
    try:
        temp=int(hour.get()) *3600 + int(minute.get()) *60 + int(second.get())
    except:
        print("Please enter the right value")
    while temp > -1:
        mins, secs = divmod(temp,60) #temp/60, round down
        hours=00
        if mins > 60:
            hours,mins = divmod(mins,60) # mins/60
        hour.set(f"{hours:02d}")
        minute.set(f"{mins:02d}")
        second.set(f"{secs:02d}")
        root.update()
        time.sleep(1)

        if (temp == 00):
            messagebox.showinfo("Time Countdown", "Time's up")

        temp-=1





root.mainloop()
