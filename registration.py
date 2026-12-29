```python
import tkinter as gui
from tkinter import messagebox
import mysql.connector


def register():

    name = e1.get()
    uname = e2.get()
    pwd = e3.get()

    if name == "" or uname == "" or pwd == "":
        messagebox.showwarning("Warning", "All fields are required")
        return

    try:
        cn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_MYSQL_PASSWORD",
            database="database1"
        )

        cur = cn.cursor()

        sql = """
        INSERT INTO user_register (name, uname, pwd)
        VALUES (%s, %s, %s)
        """

        values = (name, uname, pwd)

        cur.execute(sql, values)
        cn.commit()

        messagebox.showinfo("Success", "Registration Successful!")

        e1.delete(0, gui.END)
        e2.delete(0, gui.END)
        e3.delete(0, gui.END)

        cur.close()
        cn.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))


# Main Window
w = gui.Tk()
w.title("Student Registration")
w.geometry("350x300")

gui.Label(w, text="Student Registration",
          font=("Arial", 16)).pack(pady=10)

gui.Label(w, text="Name").pack()
e1 = gui.Entry(w)
e1.pack()

gui.Label(w, text="Username").pack()
e2 = gui.Entry(w)
e2.pack()

gui.Label(w, text="Password").pack()
e3 = gui.Entry(w, show="*")
e3.pack()

gui.Button(w, text="Register", command=register).pack(pady=10)

w.mainloop()
```
