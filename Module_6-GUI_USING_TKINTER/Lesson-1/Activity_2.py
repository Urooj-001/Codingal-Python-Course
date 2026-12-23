from tkinter import * 
from datetime import date

window = Tk()
window.title("My First Widget Window!")
window.geometry("500x500")
#adding widgets
lbl = Label(text = "Welcome!!" , fg = "white" , bg = "FireBrick" , width = 200 , height = 1)
name_lbl = Label(text = "Full Name:" , fg = "white" , bg = 'salmon')
name_entry = Entry()
def display():
    name = name_entry.get()
    global Message
    Message = "Welcome to my first Widegt Window \n Today's date is: "
    greet = 'Hello'+name+' \n' 
    text_box.insert(END,greet)
    text_box.insert(END,Message)
    text_box.insert(END,date.today())
text_box = Text(height=3)
button = Button (text='Click Here' , fg = 'white' , bg = 'FireBrick' , command = display , height = 1)

#Pack organizes the events , u mess this up u mess up da code

lbl.pack()
name_lbl.pack()
name_entry.pack()
button.pack()
text_box.pack()

window.mainloop()
                    
