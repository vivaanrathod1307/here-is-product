from tkinter import *
window=Tk()
window.title("Getting started with Widgets")
window.geometry("400x300")
lbl = Label(text="hey there" , fg="white" , bg="blue" , height=1 , width=300)
name_lbl=Label(text="Enter your Full Name" , bg="light blue")
name_entry=Entry()
number_lbl=Label(text="Enter your Class" , bg="light blue")
number_entry= Entry()
def display():
    name = name_entry.get()
    number = number_entry.get()
    global message
    message = "Welcome to the Application."
    greet = "Hello! "+name+"\n" 
    message2 = "So, your number is: "+number
    text_box.insert(END ,greet)
    text_box.insert(END,message)
    text_box.insert(END,message2)
text_box=Text(height=4)
btn = Button(text="Enter", command=display, height=1, bg="#1261A0", fg='white')
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
window.mainloop()