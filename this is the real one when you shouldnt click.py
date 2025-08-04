import tkinter as kt
from tkinter import messagebox

#make the window in kt
panjere=kt.Tk()
panjere.title("pranc")
panjere.geometry("800x800")

#makin a label that say you wanna go to hawaii
label=kt.Label(panjere, text="do you wanna come to hawaii")
label.grid(row=1 , column=0,pady=20 ,padx=20)
#making a no poll
def no_situation() :
     text=kt.Text(panjere , height=4 , width = 60 , font =("Bradley Hand ITC" , 21) , borderwidth =0)
     text.grid(row=5 , column=4)
     text.insert("1.0" , "why ")
     text.insert("1.5" , "you ")
     text.insert("1.9" , "not ")
     text.insert("1.13" , "coming ?")
     text.tag_add("purple" , "1.0", "1.3")
     text.tag_add("red" , "1.5", "1.7")
     text.tag_add("black" , "1.9", "1.11")
     text.tag_add("blue" , "1.13", "1.21")
     text.tag_config("purple",foregrond="purple")
     text.tag_config("red",foregrond="red")
     text.tag_config("black",foregrond="black")
     text.tag_config("blue",foregrond="blue")
no_poll=kt.Button(panjere , text="NO",command=lambda:no_situation)
no_poll.grid(row=2,column=0,pady=10,padx=10)
#making yes poll
def yes_situation():
  #when your mouse goes to grid(row=3, column=0,pady=10,padx=10)
  #yes_poll goes to yes_poll.grid(row=9, column=0,pady=10,padx=10)
  #when your mouse goes to yes_poll.grid(row=9, column=0,pady=10,padx=10)
  #yes_poll goes to yes_poll.grid(row=9, column=9,pady=10,padx=10)
  #its prabably a loop till click no
yes_poll=kt.button(panjere.text="yes ", command=lambda:yes situation)
yes_poll.grid(row=3, column=0,pady=10,padx=10)

