import tkinter as tk
from PIL import Image,ImageTk
from tkinter import messagebox

def login():
    if user_box.get()=="" or pass_box.get()=="":
        messagebox.showerror("Error !","Fields cannot be empty..!")
    elif user_box.get()=="Aditya" and pass_box.get()=="1234":
        messagebox.showinfo("Success..!","Login Successfully..!")
        window.destroy()
        import sms
        
    else:
        messagebox.showerror("Error","Please enter the correct deatils..!")



window=tk.Tk()
window.geometry("1280x700+50+0")
window.resizable(False,False)
window.title("Login System of Student Management System")

img=Image.open("bgg.png")
img=img.resize((1280,700))
background_img=ImageTk.PhotoImage(img)

bglabel=tk.Label(window,image=background_img)
bglabel.place(x=0,y=0)

login_frame=tk.Frame(window,background="white")
login_frame.place(x=400,y=150)

logo = Image.open("login.png")         
logo = logo.resize((130, 130))        
logo_img = ImageTk.PhotoImage(logo)   

logo_label = tk.Label(login_frame, image=logo_img,background="white")
logo_label.grid(row=0, column=0, padx=10, pady=10,columnspan=2)

username_icon=Image.open("user.png")
username_icon = username_icon.resize((32,32))        
username_icons = ImageTk.PhotoImage(username_icon)   


username_label=tk.Label(login_frame,image=username_icons,text="Username",compound="left",font=("times new roman",18,"bold"),background="white")
username_label.grid(row=1,column=0,pady=10)

user_box=tk.Entry(login_frame,font=("times new roman",18,"bold"),bd=5,fg="royalblue")
user_box.grid(row=1,column=1,pady=10,padx=20)



password_icon=Image.open("password.png")
password_icon = password_icon.resize((32,32))        
password_icons = ImageTk.PhotoImage(password_icon)   


Password_label = tk.Label(login_frame, image=password_icons, text="Password", compound="left", font=("times new roman",18,"bold"), background="white")
Password_label.grid(row=2, column=0, pady=10)


pass_box=tk.Entry(login_frame,font=("times new roman",18,"bold"),bd=5,fg="royalblue")
pass_box.grid(row=2,column=1,pady=10,padx=20)

login_button=tk.Button(login_frame,text="Login",font=("times new roman",12,"bold"),width=15,fg="white",bg="cornflowerblue",activebackground="cornflowerblue",activeforeground="white",cursor="hand2",command=login)
login_button.grid(row=3,column=1,pady=10,padx=20)




window.mainloop()