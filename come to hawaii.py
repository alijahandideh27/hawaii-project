import tkinter as kt
import random
from tkinter import messagebox

#make the window in kt
panjere=kt.Tk()
panjere.title("pranc")
panjere.geometry("600x400")
label=kt.Label(panjere, text="do you wanna come to hawaii")
label.grid(row=1 , column=0,pady=20 ,padx=20)





#making a poll
#poll = list(no_poll) + list(yes_poll) 

#making a no poll
def no_situation() :
    text=kt.Text(panjere , height=4 , width = 60 , font =("Bradley Hand ITC", 21) , borderwidth =0)
    text.grid(row=5 , column=4)
    
   
    text.insert("1.0" , "why ")
    text.insert("1.5" , "you ")
    text.insert("1.9" , "not ")
    text.insert("1.13" , "coming ?")
    text.tag_add("purple" , "1.0", "1.3")
    text.tag_add("red" , "1.4", "1.7")
    text.tag_add("black" , "1.8", "1.11")
    text.tag_add("blue" , "1.12", "1.20")
    text.tag_config("purple", foreground="purple")
    text.tag_config("red", foreground="red")
    text.tag_config("black", foreground="black")
    text.tag_config("blue", foreground="blue")
    text.config(state="disable")
    
no_poll=kt.Button(panjere , text="NO",command=no_situation)
no_poll.place(x=300 , y =150)






#yes situatin

def yes_situation():
    new_x=random.randint(0,500)
    new_y=random.randint(0,300)
    yes_poll.place(x=new_x , y=new_y)



yes_poll=kt.Button(panjere, text="yes" , command=yes_situation)
yes_poll.place(x=200 , y =150)
yes_poll.bind("<Enter>" ,lambda event: yes_situation())


panjere.mainloop()