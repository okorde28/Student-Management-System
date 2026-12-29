```python
import tkinter as gui
from tkinter import messagebox
import mysql.connector


def find():

    rollno = e1.get()

    if rollno == "":
        messagebox.showwarning("Warning", "Enter Roll Number")
        return

    try:
        rollno = int(rollno)

        cn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_MYSQL_PASSWORD",
            database="database1"
        )

        cur = cn.cursor()

        sql = """
        SELECT rollno, name, sub1, sub2
        FROM student_marks
        WHERE rollno = %s
        """

        cur.execute(sql, (rollno,))
        result = cur.fetchone()

        if result:

            roll, name, sub1, sub2 = result

            total = sub1 + sub2

            if sub1 >= 40 and sub2 >= 40:
                status = "PASS"
            else:
                status = "FAIL"

            output = (
                f"Roll Number: {roll}\n"
                f"Name: {name}\n"
                f"Subject 1: {sub1}\n"
                f"Subject 2: {sub2}\n"
                f"Total: {total}\n"
                f"Result: {status}"
            )

            result_label.config(text=output)

        else:
            result_label.config(text="Student Not Found")

        cur.close()
        cn.close()

    except ValueError:
        messagebox.showerror("Error", "Enter valid Roll Number")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))


# Main Window
w = gui.Tk()
w.title("Find Student Result")
w.geometry("350x350")

gui.Label(
    w,
    text="Find Student Result",
    font=("Arial", 16)
).pack(pady=10)

gui.Label(w, text="Enter Roll Number").pack()
e1 = gui.Entry(w)
e1.pack()

gui.Button(w, text="Find Result", command=find).pack(pady=15)

result_label = gui.Label(
    w,
    text="",
    font=("Arial", 11),
    justify="left"
)
result_label.pack(pady=10)

w.mainloop()
