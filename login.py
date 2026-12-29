```python
import tkinter as gui
from tkinter import messagebox
import mysql.connector


def login():

    uname = e1.get()
    pwd = e2.get()

    if uname == "" or pwd == "":
        messagebox.showwarning("Warning", "Enter Username and Password")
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
        SELECT * FROM user_register
        WHERE uname = %s AND pwd = %s
        """

        values = (uname, pwd)

        cur.execute(sql, values)

        result = cur.fetchone()

        if result:
            messagebox.showinfo(
                "Login Successful",
                "Welcome " + result[0]
            )
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )

        cur.close()
        cn.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))


# Main Window
w = gui.Tk()
w.title("Student Login")
w.geometry("350x250")

gui.Label(
    w,
    text="Student Login",
    font=("Arial", 16)
).pack(pady=10)

gui.Label(w, text="Username").pack()
e1 = gui.Entry(w)
e1.pack()

gui.Label(w, text="Password").pack()
e2 = gui.Entry(w, show="*")
e2.pack()

gui.Button(
    w,
    text="Login",
    command=login
).pack(pady=15)

w.mainloop()
```
