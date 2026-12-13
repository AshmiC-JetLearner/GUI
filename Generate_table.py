from tkinter import *
import tkinter
from tkinter.ttk import * # for combobox

root=Tk()
root.title("Mathmatical table generator")
root.geometry('400x500')
root.config(background='blue')

title=Label(root,text='Table',background='purple',
            foreground='purple',font=("Arial",25,'bold'))
caption=Label(root, text='Number and Range',background='white',
              foreground='purple',font=('Arial',15,'bold'))

title.grid(row=1,column=3,pady=25,padx=50)
caption.grid(row=4,column=3,pady=25,padx=50)

#comboboxcreation
theNum=IntVar()
numbers=Combobox(root,textvariable=theNum,width=5,)
numbers.grid(row=40,column=5)

#adding combobox drop down list
numbers['values']=tuple(range(151))

# creating radio button
endVal=IntVar()
r10=Radiobutton(root,text='10',variable=endVal,values=10)
r20=Radiobutton(root,text='20',variables=endVal,values=20)
r30=Radiobutton(root,text='30',variables=endVal,values=20)
root.mainloop()

#set the default value
endVal.set(10) 

generate_btn=Button(root, text='Generate',background='white',
                    foreground='purple',command=None)
generate_btn.grid(row=80,column=20)
