import tkinter as tk
from tkinter import messagebox
from student import Student
from storage import save_student, load_students, count_students, search_student_name


def add_student():
    name = name_entry.get()
    age = age_entry.get()

    if name and age.isdigit():
        s = Student(name, int(age))
        save_student(s)
        messagebox.showinfo("Success", f"Student {name} added!")
        name_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        refresh_students()
    else:
        messagebox.showwarning("Invalid Input", "Enter valid name and age.")


def refresh_students():
    student_list.delete(0, tk.END)
    students = load_students()
    if students:
        for s in students:
            student_list.insert(tk.END, f"{s.name} - Age {s.age}")
    else:
        student_list.insert(tk.END, "No students found.")


def count_all_students():
    total = count_students()
    messagebox.showinfo("Total Students", f"Total students: {total}")


def search_student():
    name = search_entry.get()
    if name:
        found = search_student_name(name, return_obj=True)
        if found:
            messagebox.showinfo("Found", f"Name: {found.name}, Age: {found.age}")
        else:
            messagebox.showwarning("Not Found", f"No student named {name} found.")
    else:
        messagebox.showwarning("Input Required", "Enter a name to search.")


# ------------------ GUI ------------------
root = tk.Tk()
root.title("🎓 Student Management System")
root.geometry("600x400")
root.config(bg="#f0f4f7")  # soft background

# Title
tk.Label(root, text="Student Management System", 
         font=("Arial", 18, "bold"), 
         bg="#4a90e2", fg="white", 
         pady=10).pack(fill="x")

# Frame for adding student
frame_add = tk.Frame(root, bg="#f0f4f7", pady=10)
frame_add.pack()

tk.Label(frame_add, text="Name:", font=("Arial", 12), bg="#f0f4f7").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(frame_add, font=("Arial", 12))
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_add, text="Age:", font=("Arial", 12), bg="#f0f4f7").grid(row=1, column=0, padx=5, pady=5)
age_entry = tk.Entry(frame_add, font=("Arial", 12))
age_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(frame_add, text="Add Student", command=add_student, 
          bg="#4caf50", fg="white", font=("Arial", 12), width=15).grid(row=0, column=2, rowspan=2, padx=10)

# Frame for student list
frame_list = tk.Frame(root, bg="#f0f4f7")
frame_list.pack(pady=10, fill="both", expand=True)

tk.Label(frame_list, text="Students List", font=("Arial", 14, "bold"), bg="#f0f4f7").pack()

student_list = tk.Listbox(frame_list, font=("Arial", 12), width=50, height=8, bg="white", fg="black")
student_list.pack(pady=5)
refresh_students()

# Frame for search & actions
frame_actions = tk.Frame(root, bg="#f0f4f7", pady=10)
frame_actions.pack()

search_entry = tk.Entry(frame_actions, font=("Arial", 12), width=20)
search_entry.grid(row=0, column=0, padx=5)

tk.Button(frame_actions, text="Search", command=search_student, 
          bg="#2196f3", fg="white", font=("Arial", 12), width=10).grid(row=0, column=1, padx=5)

tk.Button(frame_actions, text="Count Students", command=count_all_students, 
          bg="#ff9800", fg="white", font=("Arial", 12), width=15).grid(row=0, column=2, padx=5)

tk.Button(frame_actions, text="Exit", command=root.quit, 
          bg="#f44336", fg="white", font=("Arial", 12), width=10).grid(row=0, column=3, padx=5)

root.mainloop()

