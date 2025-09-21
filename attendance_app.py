import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import date

# ------------------ DATABASE CONNECTION ------------------
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",        # <-- apna MySQL username
        password="Shivi@1109",        # <-- agar password hai to yaha likho
        database="attendance_system"
    )
    cursor = conn.cursor()
except Exception as e:
    print("Database Connection Failed:", e)


# ------------------ ADD STUDENT FUNCTION ------------------
def add_student():
    name = entry_name.get()
    roll_no = entry_roll.get()
    course = entry_course.get()
    year = entry_year.get()

    if name and roll_no and course and year:
        try:
            cursor.execute(
                "INSERT INTO students (name, roll_no, course, year) VALUES (%s, %s, %s, %s)",
                (name, roll_no, course, year)
            )
            conn.commit()
            messagebox.showinfo("Success", "Student added successfully!")
            fetch_students()
            clear_fields()
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {e}")
    else:
        messagebox.showwarning("Input Error", "Please fill all fields")


# ------------------ FETCH STUDENT LIST ------------------
def fetch_students():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", tk.END, values=row)


# ------------------ MARK ATTENDANCE ------------------
def mark_attendance(status):
    selected_item = tree.selection()
    if selected_item:
        student_id = tree.item(selected_item)['values'][0]  # student id
        try:
            cursor.execute(
                "INSERT INTO attendance (student_id, status, date) VALUES (%s, %s, %s)",
                (student_id, status, date.today())
            )
            conn.commit()
            messagebox.showinfo("Success", f"Attendance marked as {status}")
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {e}")
    else:
        messagebox.showwarning("Selection Error", "Please select a student")


# ------------------ CLEAR INPUT FIELDS ------------------
def clear_fields():
    entry_name.delete(0, tk.END)
    entry_roll.delete(0, tk.END)
    entry_course.delete(0, tk.END)
    entry_year.delete(0, tk.END)


# ------------------ GUI DESIGN ------------------
root = tk.Tk()
root.title("Student Attendance Management System")
root.geometry("800x500")

# --- Add Student Frame ---
frame_add = tk.LabelFrame(root, text="Add Student", padx=10, pady=10)
frame_add.pack(fill="x", padx=20, pady=10)

tk.Label(frame_add, text="Name").grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(frame_add)
entry_name.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_add, text="Roll No").grid(row=0, column=2, padx=5, pady=5)
entry_roll = tk.Entry(frame_add)
entry_roll.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_add, text="Course").grid(row=1, column=0, padx=5, pady=5)
entry_course = tk.Entry(frame_add)
entry_course.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_add, text="Year").grid(row=1, column=2, padx=5, pady=5)
entry_year = tk.Entry(frame_add)
entry_year.grid(row=1, column=3, padx=5, pady=5)

btn_add = tk.Button(frame_add, text="Add Student", command=add_student)
btn_add.grid(row=0, column=4, rowspan=2, padx=10, pady=5)


# --- Student List Frame ---
frame_list = tk.LabelFrame(root, text="Student List", padx=10, pady=10)
frame_list.pack(fill="both", expand=True, padx=20, pady=10)

columns = ("ID", "Name", "Roll No", "Course", "Year")
tree = ttk.Treeview(frame_list, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.pack(fill="both", expand=True)


# --- Attendance Buttons ---
frame_attendance = tk.LabelFrame(root, text="Attendance", padx=10, pady=10)
frame_attendance.pack(fill="x", padx=20, pady=10)

btn_present = tk.Button(frame_attendance, text="Present", bg="green", fg="white",
                        command=lambda: mark_attendance("Present"))
btn_present.pack(side="left", padx=20, pady=5)

btn_absent = tk.Button(frame_attendance, text="Absent", bg="red", fg="white",
                       command=lambda: mark_attendance("Absent"))
btn_absent.pack(side="left", padx=20, pady=5)

btn_refresh = tk.Button(frame_attendance, text="Refresh List", command=fetch_students)
btn_refresh.pack(side="right", padx=20, pady=5)


# --- Load Student Data Initially ---
fetch_students()

root.mainloop()




