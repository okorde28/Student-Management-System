```python
import tkinter as gui
from tkinter import messagebox
import mysql.connector


def save():

    rollno = e1.get()
    name = e2.get()
    sub1 = e3.get()
    sub2 = e4.get()

    if not rollno or not name or not sub1 or not sub2:
        messagebox.showwarning("Warning", "All fields are required")
        return

    try:
        rollno = int(rollno)
        sub1 = int(sub1)
        sub2 = int(sub2)

        if not (0 <= sub1 <= 100 and 0 <= sub2 <= 100):
            messagebox.showerror("Error", "Marks must be between 0 and 100")
            return

        cn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_MYSQL_PASSWORD",
            database="database1"
        )

        cur = cn.cursor()

        sql = """
        INSERT INTO student_marks
        (rollno, name, sub1, sub2)
        VALUES (%s, %s, %s, %s)
        """

        values = (rollno, name, sub1, sub2)

        cur.execute(sql, values)
        cn.commit()

        messagebox.showinfo("Success", "Student Marks Saved!")

        e1.delete(0, gui.END)
        e2.delete(0, gui.END)
        e3.delete(0, gui.END)
        e4.delete(0, gui.END)

        cur.close()
        cn.close()

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))


# Main Window
w = gui.Tk()
w.title("Student Marks Entry")
w.geometry("350x350")

gui.Label(
    w,
    text="Student Marks Entry",
    font=("Arial", 16)
).pack(pady=10)

gui.Label(w, text="Roll Number").pack()
e1 = gui.Entry(w)
e1.pack()

gui.Label(w, text="Student Name").pack()
e2 = gui.Entry(w)
e2.pack()

gui.Label(w, text="Subject 1 Marks").pack()
e3 = gui.Entry(w)
e3.pack()

gui.Label(w, text="Subject 2 Marks").pack()
e4 = gui.Entry(w)
e4.pack()

gui.Button(w, text="Save Marks", command=save).pack(pady=15)

w.mainloop()
```
