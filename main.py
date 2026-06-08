from tkinter import *
from tkinter import ttk, messagebox
from db import Database

db = Database("Employees.db")

root = Tk()
root.title("Employee Management System")
root.geometry("1310x515+0+0")
root.resizable(False, False)
root.configure(bg="#2c3e50")

name = StringVar()
age = StringVar()
job = StringVar()
email = StringVar()
gender = StringVar()
contact = StringVar()

# ===== Functions =====
def displayAll():
    tv.delete(*tv.get_children())
    for row in db.fetch():
        tv.insert("", END, values=row)

def clearAll():
    name.set("")
    age.set("")
    job.set("")
    email.set("")
    gender.set("")
    contact.set("")
    txtAddress.delete(1.0, END)

def add_emp():
    if name.get() == "" or age.get() == "" or job.get() == "" or email.get() == "" or gender.get() == "" or contact.get() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    db.insert(name.get(), age.get(), job.get(), email.get(), gender.get(), contact.get(), txtAddress.get(1.0, END))
    clearAll()
    displayAll()
    messagebox.showinfo("Success", "Employee added successfully")

def getData(event):
    selected = tv.focus()
    if selected == "":
        return

    row = tv.item(selected)["values"]

    name.set(row[1])
    age.set(row[2])
    job.set(row[3])
    email.set(row[4])
    gender.set(row[5])
    contact.set(row[6])

    txtAddress.delete(1.0, END)
    txtAddress.insert(END, row[7])

def update_emp():
    selected = tv.focus()
    if selected == "":
        messagebox.showerror("Error", "Please select employee")
        return

    row = tv.item(selected)["values"]

    db.update(row[0], name.get(), age.get(), job.get(), email.get(), gender.get(), contact.get(), txtAddress.get(1.0, END))
    clearAll()
    displayAll()
    messagebox.showinfo("Success", "Employee updated successfully")

def delete_emp():
    selected = tv.focus()
    if selected == "":
        messagebox.showerror("Error", "Please select employee")
        return

    row = tv.item(selected)["values"]

    db.delete(row[0])
    clearAll()
    displayAll()
    messagebox.showinfo("Success", "Employee deleted successfully")

def hide():
    root.geometry("360x515+0+0")

def show():
    root.geometry("1310x515+0+0")


# ===== Entries Frame =====
entries_frame = Frame(root, bg="#2c3e50")
entries_frame.place(x=1, y=1, width=360, height=510)

title = Label(entries_frame, text="Employee Company",
              font=("Calibri", 18, "bold"),
              bg="#2c3e50", fg="white")
title.place(x=10, y=1)

btnhide = Button(entries_frame, text="HIDE", command=hide)
btnhide.place(x=250, y=10, width=50, height=30)

btnshow = Button(entries_frame, text="SHOW", command=show)
btnshow.place(x=305, y=10, width=50, height=30)

Label(entries_frame, text="Name", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=50)
txtName = Entry(entries_frame, textvariable=name, font=("Calibri", 16))
txtName.place(x=120, y=50, width=230)

Label(entries_frame, text="Job", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=90)
txtJob = Entry(entries_frame, textvariable=job, font=("Calibri", 16))
txtJob.place(x=120, y=90, width=230)

Label(entries_frame, text="Gender", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=130)
comboGender = ttk.Combobox(entries_frame, textvariable=gender,
                           font=("Calibri", 16), state="readonly")
comboGender["values"] = ("Male", "Female")
comboGender.place(x=120, y=130, width=230)

Label(entries_frame, text="Age", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=170)
txtAge = Entry(entries_frame, textvariable=age, font=("Calibri", 16))
txtAge.place(x=120, y=170, width=230)

Label(entries_frame, text="Email", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=210)
txtEmail = Entry(entries_frame, textvariable=email, font=("Calibri", 16))
txtEmail.place(x=120, y=210, width=230)

Label(entries_frame, text="Mobile", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=250)
txtContact = Entry(entries_frame, textvariable=contact, font=("Calibri", 16))
txtContact.place(x=120, y=250, width=230)

Label(entries_frame, text="Address :", font=("Calibri", 16),
      bg="#2c3e50", fg="white").place(x=10, y=290)
txtAddress = Text(entries_frame, font=("Calibri", 14))
txtAddress.place(x=10, y=325, width=340, height=70)

# ===== Buttons =====
btn_frame = Frame(entries_frame, bg="#2c3e50", bd=1, relief=SOLID)
btn_frame.place(x=10, y=405, width=340, height=100)

Button(btn_frame, text="Add Details", command=add_emp,
       bg="#16a085", fg="white", font=("Calibri", 13, "bold")).place(x=5, y=5, width=160, height=40)

Button(btn_frame, text="Delete Details", command=delete_emp,
       bg="#e74c3c", fg="white", font=("Calibri", 13, "bold")).place(x=170, y=5, width=160, height=40)

Button(btn_frame, text="Update Details", command=update_emp,
       bg="#2980b9", fg="white", font=("Calibri", 13, "bold")).place(x=5, y=50, width=160, height=40)

Button(btn_frame, text="Clear Details", command=clearAll,
       bg="#f39c12", fg="white", font=("Calibri", 13, "bold")).place(x=170, y=50, width=160, height=40)


# ===== Table Frame =====
table_frame = Frame(root, bg="#ecf0f1")
table_frame.place(x=365, y=1, width=940, height=510)

style = ttk.Style()
style.configure("mystyle.Treeview", font=("Calibri", 12), rowheight=35)
style.configure("mystyle.Treeview.Heading", font=("Calibri", 13, "bold"))

tv = ttk.Treeview(table_frame,
                  columns=(1, 2, 3, 4, 5, 6, 7, 8),
                  style="mystyle.Treeview")

tv.heading("1", text="ID")
tv.column("1", width=50)

tv.heading("2", text="Name")
tv.column("2", width=130)

tv.heading("3", text="Age")
tv.column("3", width=70)

tv.heading("4", text="Job")
tv.column("4", width=130)

tv.heading("5", text="Email")
tv.column("5", width=180)

tv.heading("6", text="Gender")
tv.column("6", width=90)

tv.heading("7", text="Contact")
tv.column("7", width=120)

tv.heading("8", text="Address")
tv.column("8", width=170)

tv["show"] = "headings"
tv.bind("<ButtonRelease-1>", getData)
tv.place(x=0, y=0, width=940, height=510)

displayAll()

root.mainloop()