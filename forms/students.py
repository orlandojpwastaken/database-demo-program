import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection

class StudentsForm:
    def __init__(self, master, embedded=False):
        if embedded:
            # Use the provided frame directly
            self.win = master
        else:
            # Create new window
            self.win = tk.Toplevel(master)
            self.win.title("Manage Students")
            self.win.geometry("600x500")

        # Table
        self.tree = ttk.Treeview(
            self.win,
            columns=("id", "name", "major", "year"),
            show="headings"
        )
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("major", text="Major")
        self.tree.heading("year", text="Year")

        self.tree.pack(fill="both", expand=True)

        # Bind row click
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Entry Form
        form = tk.Frame(self.win)
        form.pack(pady=10)

        tk.Label(form, text="Name").grid(row=0, column=0)
        tk.Label(form, text="Major").grid(row=1, column=0)
        tk.Label(form, text="Year").grid(row=2, column=0)

        self.name_entry = tk.Entry(form)
        self.major_entry = tk.Entry(form)
        self.year_entry = tk.Entry(form)

        self.name_entry.grid(row=0, column=1)
        self.major_entry.grid(row=1, column=1)
        self.year_entry.grid(row=2, column=1)

        # Hidden ID for update
        self.selected_id = None

        # Buttons
        btn_frame = tk.Frame(self.win)
        btn_frame.pack()

        tk.Button(btn_frame, text="Add", width=10, command=self.add_student).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update", width=10, command=self.update_student).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete", width=10, command=self.delete_student).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Clear", width=10, command=self.clear_fields).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Refresh", width=10, command=self.load_students).grid(row=0, column=4, padx=5)

        # Load initial data
        self.load_students()

    def clear_fields(self):
        # Clear all entry fields
        self.name_entry.delete(0, tk.END)
        self.major_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.selected_id = None

    # Load Table
    def load_students(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT student_id, name, major, year FROM Students")
        rows = cur.fetchall()

        for r in rows:
            self.tree.insert("", tk.END, values=r)

        conn.close()

    # Insertion
    def add_student(self):
        name = self.name_entry.get()
        major = self.major_entry.get()
        year = self.year_entry.get()

        if "" in (name, major, year):
            messagebox.showerror("Error", "All fields are required.")
            return

        conn = get_connection()
        cur = conn.cursor()
        
        try:
            cur.execute(
                "INSERT INTO Students (name, major, year) VALUES (%s, %s, %s)",
                (name, major, year)
            )
            conn.commit()
            messagebox.showinfo("Success", "Student added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_students()

    # Row Selection
    def on_row_select(self, event):
        selected = self.tree.focus()
        if not selected:
            return

        values = self.tree.item(selected, "values")
        self.selected_id = values[0]

        self.clear_fields()
        
        self.name_entry.insert(0, values[1])
        self.major_entry.insert(0, values[2])
        self.year_entry.insert(0, values[3])

    # Updating Information
    def update_student(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Select a student first.")
            return

        name = self.name_entry.get()
        major = self.major_entry.get()
        year = self.year_entry.get()

        conn = get_connection()
        cur = conn.cursor()
        
        try:
            cur.execute(
                "UPDATE Students SET name=%s, major=%s, year=%s WHERE student_id=%s",
                (name, major, year, self.selected_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "Student updated.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_students()

    # Deletion
    def delete_student(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Select a student first.")
            return

        conn = get_connection()
        cur = conn.cursor()
        
        # Check if student is enrolled in any courses
        cur.execute("SELECT COUNT(*) FROM Enrollments WHERE student_id=%s", (self.selected_id,))
        enrollment_count = cur.fetchone()[0]
        
        if enrollment_count > 0:
            messagebox.showerror(
                "Deletion Not Allowed", 
                f"Cannot delete student. This student is enrolled in {enrollment_count} course(s). "
                "Please remove all enrollments first before deleting the student."
            )
            conn.close()
            return
        
        # If no enrollments exist, proceed with deletion
        try:
            cur.execute("DELETE FROM Students WHERE student_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "Student deleted.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_students()