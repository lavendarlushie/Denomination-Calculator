from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root=Tk()
root.title("Denomination Calculator")
root.geometry("500x400")
root.configure(bg="#b36262")

upload_img = Image.open("unnamed.png")
upload_img = upload_img.resize((300, 300))
upload_photo = ImageTk.PhotoImage(upload_img)

label=Label(root, image=upload_photo, bg="#b36262")
label.place(x=150, y=20)

lbl1=Label(root, text="Welcome to Denomination Calculator", font=("Arial", 20, "bold"), bg="#b36262", fg="white")
lbl1.place(x=50, y=10,anchor=CENTER)

def msg():
    msgbox=messagebox.showinfo("Alert!", "This application helps you calculate the denominations of currency.")
    if msgbox=="ok":
        topwindow()

btn1=Button(root, text="Let's get started", font=("Arial", 16, "bold"), bg="white", fg="#b36262", command=msg)   
btn1.place(x=250, y=350, anchor=CENTER)

def topwindow():
    top=Toplevel()
    top.title("Denomination Details")
    top.geometry("400x300")
    top.configure(bg="#2d6966")
    
    lbl2=Label(top, text="Denomination Calculator", font=("Arial", 18, "bold"), bg="#b36262", fg="white")
    lbl2.pack(pady=20)
    
    lbl3=Label(top, text="This tool will help you break down amounts into denominations.", font=("Arial", 12), bg="#b36262", fg="white")
    lbl3.pack(pady=10)
    label=Label(top, text="Enter total amount", font=("Arial", 10), bg="#b36262", fg="white")
    entry=Entry(top)
    
    l1=Label(top, text="2000", font=("Arial", 10), bg="#b36262", fg="white")
    l2=Label(top, text="500", font=("Arial", 10), bg="#b36262", fg="white")
    l3=Label(top, text="100", font=("Arial", 10), bg="#b36262", fg="white") 
       
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    
    def calculater():
        try:
            global amount
            amount=int(entry.get())
            n2000=amount//2000
            n500=(amount%2000)//500
            n100=((amount%2000)%500)//100
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t1.insert(0, str(n2000))
            t2.insert(0, str(n500))
            t3.insert(0, str(n100))
        
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer amount.")
    
    btn2=Button(top, text="Calculate", font=("Arial", 12, "bold"), bg="white", fg="#b36262", command=calculater)    
    label.place(x=50, y=100)
    entry.place(x=200, y=100)
    l1.place(x=50, y=150)
    t1.place(x=200, y=150)
    l2.place(x=50, y=200)
    t2.place(x=200, y=200)
    l3.place(x=50, y=250)
    t3.place(x=200, y=250)
    btn2.place(x=150, y=280)
    
    
    
    top.mainloop()
root.mainloop()