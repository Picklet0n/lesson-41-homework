from tkinter import * 

root = Tk()
root.title("Converter")
root.geometry("400x300")

def convert():
    try:
        c = int(e1.get())/0.393701
        result.config(text=f"Anser: {c}")
    except:
        pass

lbl1 = Label(root,text = "Enter a length in inches below.")
e1 = Entry(root)

lbl1.pack()
e1.pack()
    
btn = Button(text = "calculate", command = convert)
btn.pack()

convert()
result=Label(text="Answer: ",fg="black")
result.pack()
root.mainloop()