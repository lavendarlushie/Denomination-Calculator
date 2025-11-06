from tkinter import *

root=Tk()
root.title("Main Window")
root.geometry("400x300")

def top_window():
    top=Toplevel()
    top.title("Top Level Window")
    top.geometry("300x200")
    lbl=Label(top, text="This is a Top Level Window")
    lbl.pack(pady=20)
    top.mainloop()
    
btn=Button(root, text="Open Top Level Window", command=top_window)
lbl=Label(root, text="This is the Main Window")
btn.pack(pady=20)
lbl.pack(pady=5)

root.mainloop()