from tkinter import *
from tkinter.filedialog import *
root=Tk()

root.title('Memorizer app')
root.geometry('500x600')
root.config(background='pink')





#app designing
fopen=Button(root,text='Open',bd=5,bg='white',
             fg='purple',command=None,width=15)
ldelete=Button(root,text='Delete',bd=5,bg='white',
            fg='purple',command=None,width=15)
fsave=Button(root,text='Save',bd=5,bg='white',
            fg='purple',command=None,width=15)
ladd=Button(root,text='Add',bd=5,bg='white',
            fg='purple',command=None,width=15)
item=Entry(root, width=35)

fopen.pack(side=LEFT,padx=5,pady=5)
fsave.pack(side=RIGHT,padx=5,pady=5)
ladd.pack(side=TOP,padx=5,pady=5)
item.pack(side=TOP,padx=5,pady=5)
ldelete.pack(side=TOP,padx=5,pady=5)




root.mainloop()
