import tkinter as tk
from tkinter import messagebox
import random





window = tk.Tk()
window.state("zoomed")
window.configure(bg="#917425")


l=tk.Label(
    window,
    text=("Fifa World Cup Jerseys"),
    font=("Italian","30","bold"),
    fg=("#FFFFFF"),
    bg=("#917425")
)
l.grid(
    pady=5,
    row=0,
    column=0,
    columnspan=5

)






images=[]



def size():
    size_window = tk.Toplevel(window)
    size_window.title("size")
    size_window.geometry('400x320')
    label = tk.Label(size_window, text="Please Choose Your Size",font=("Ariel","20","bold"))
    label.pack(pady=5)
    l2=tk.Label(
    size_window,
    text=("(You Should Enaple Location)"),
    font=("Italian","15"),
    fg=("#000000"),
    )

    l2.pack(
    pady=5,
    )

    s = tk.StringVar(value="Small")
    r1 = tk.Radiobutton(size_window, text="Small",font=("Ariel",14), variable=s, value="Small")
    r2 = tk.Radiobutton(size_window, text="Medium",font=("Ariel",14), variable=s, value="Medium")
    r3 = tk.Radiobutton(size_window, text="Large",font=("Ariel",14), variable=s, value="Large")
    r1.pack(pady=5)
    r2.pack(pady=5)
    r3.pack(pady=5)
    def confirm():
        if s.get() == "":
            messagebox.showwarning("Warning", "Please choose a size first")
        else:
            messagebox.showinfo('OK',f"Purchase successful \nCash payment \n Your Size is {s.get()} \n We have Learned Your Locatin , Please Wait order")
            size_window.destroy()

    confirm_btn = tk.Button(size_window, text="Confirm", font=("Ariel","14"), command=confirm)
    confirm_btn.pack(pady=10)

for x in range(10):
    random.seed(x)
    price=random.choice([600,500,200,250,400,350,300])
    shirt_frame = tk.Frame(
        window,
        bd=3,
        relief="ridge",
        width=250,
        height=250,
        bg="#FFFFFF"
    )

    shirt_frame.grid(
        row=x // 5 +1,
        column=x % 5,
        padx=15,
        pady=10
    )




    image_frame = tk.Frame(
        shirt_frame,
        width=245,
        height=200
    )

    image_frame.pack(
        side="top",
        fill="x"
    )
    i=tk.PhotoImage(
        file=f"C:/Users/hp/Downloads/Project/image/{x}.png"
    )
    images.append(i)

    image_label=tk.Label(
        image_frame,
        image=i
    )
    image_label.pack(
    )

    price_label = tk.Label(
        shirt_frame,
        text=f"{price}EGP",
        font=("Arial", 14)
    )

    price_label.pack(
        side="top"
    )

    button_frame = tk.Frame(
        shirt_frame,
        bd=2,
        relief="solid",
        height=50
    )

    button_frame.pack(
        side="bottom",
        fill="x"
    )


    button = tk.Button(
        button_frame,
        text="buy",
        font=("Ariel",'10'),
        bg="#00FF80",
        command=size
    )

    button.pack(
        fill='y',
        ipadx=50,
        expand=True
    )

window.mainloop()