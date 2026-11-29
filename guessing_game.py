from tkinter import*
import tkinter.messagebox
import math
import random

root=Tk()
root.minsize(350,300)
root.title('Guess the number game')
root.config(bg='green')
number=random.randint(1,50)

#function
def check_num():
    guess=text_guess.get()
    guess=int(guess)
    if guess > number:
        tkinter.messagebox.showinfo('HIGH','Your guess is too high.')

    if guess < number:
        tkinter.messagebox.showinfo('LOW',"Your guess is too low")

    if guess == number:
        tkinter.messagebox.showinfo('CONGRATS','You got it!')

def btn_confirm():
    myname=text_name.get()
    tkinter.messagebox.showinfo("WELCOME",'Well '+ myname +' I am thinking of a number between 1 and 50. Make a guess.')


# design
welcomelabel=Label(root, text='Welcome to our guessing game'
                   ,bg='blue',fg='white')
welcomelabel.pack()

label_name=Label(root, text='What is your name?',
                 bg='blue',fg='white')
label_name.place(x=5,y=60)

text_name=Entry(root,width=20)
text_name.place(x=5,y=100)


btnok=tkinter.Button(root,text='OK', bd=5,
             fg='pink',command=btn_confirm)
btnok.place(x=250,y=100)

label_guess=Label(root,text='Take a guess')
label_guess.place(x=5,y=180)

text_guess=Entry(root,width=15)
btn_check=Button(root,text='Guess',command=check_num)
text_guess.place(x=5,y=200)
btn_check.place(x=250,y=180)


root.mainloop()
