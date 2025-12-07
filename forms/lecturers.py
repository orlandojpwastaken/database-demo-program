import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection

class LecturersForm:
    def __init__(self, master, embedded=False):
        if embedded:
            # Use the provided frame directly
            self.win = master
        else:
            # Create new window
            self.win = tk.Toplevel(master)
            self.win.title("Manage Lecturers")
            self.win.geometry("600x500")

        # Table
        self.tree = ttk.Treeview(
            self.win,
            columns=("id", "name", "dept"),
            show="headings"
        )
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("dept", text="Department")
        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Entry Form
        form = tk.Frame(self.win)
        form.pack(pady=10)

        tk.Label(form, text="Name").grid(row=0, column=0)
        tk.Label(form, text="Department").grid(row=1, column=0)

        self.name_entry = tk.Entry(form)
        self.dept_entry = tk.Entry(form)

        self.name_entry.grid(row=0, column=1)
        self.dept_entry.grid(row=1, column=1)

        self.selected_id = None

        # Buttons
        btns = tk.Frame(self.win)
        btns.pack(pady=10)

        tk.Button(btns, text="Add", width=10, command=self.add_lecturer).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Update", width=10, command=self.update_lecturer).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Delete", width=10, command=self.delete_lecturer).grid(row=0, column=2, padx=5)
        tk.Button(btns, text="Clear", width=10, command=self.clear_fields).grid(row=0, column=3, padx=5)
        tk.Button(btns, text="Refresh", width=10, command=self.load_lecturers).grid(row=0, column=4, padx=5)

        self.load_lecturers()

    def clear_fields(self):
        # Clear all entry fields
        self.name_entry.delete(0, tk.END)
        self.dept_entry.delete(0, tk.END)
        self.selected_id = None

    # Load table
    def load_lecturers(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT lecturer_id, name, department FROM Lecturers")
        rows = cur.fetchall()

        for r in rows:
            self.tree.insert("", tk.END, values=r)

        conn.close()

    # Insertion
    def add_lecturer(self):
        name = self.name_entry.get()
        dept = self.dept_entry.get()

        if "" in (name, dept):
            messagebox.showerror("Error", "All fields are required.")
            return

        conn = get_connection()
        cur = conn.cursor()
        
        try:
            cur.execute(
                "INSERT INTO Lecturers (name, department) VALUES (%s, %s)",
                (name, dept)
            )
            conn.commit()
            messagebox.showinfo("Success", "Lecturer added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_lecturers()

    # Selection
    def on_row_select(self, event):
        selected = self.tree.focus()
        if not selected:
            return

        values = self.tree.item(selected, "values")
        self.selected_id = values[0]

        self.clear_fields()
        
        self.name_entry.insert(0, values[1])
        self.dept_entry.insert(0, values[2])

    # Updating info
    def update_lecturer(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Select a lecturer first.")
            return

        name = self.name_entry.get()
        dept = self.dept_entry.get()

        conn = get_connection()
        cur = conn.cursor()
        
        try:
            cur.execute(
                "UPDATE Lecturers SET name=%s, department=%s WHERE lecturer_id=%s",
                (name, dept, self.selected_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "Lecturer updated.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_lecturers()

    # Deletion
    def delete_lecturer(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Select a lecturer first.")
            return

        conn = get_connection()
        cur = conn.cursor()

        # Prevent deletion if lecturer teaches a course
        cur.execute("SELECT COUNT(*) FROM Courses WHERE lecturer_id = %s", (self.selected_id,))
        course_count = cur.fetchone()[0]
        if course_count > 0:
            messagebox.showerror(
                "Deletion Not Allowed", 
                f"Cannot delete lecturer. This lecturer is assigned to {course_count} course(s). "
                "Please reassign all courses to other lecturers first before deleting this lecturer."
            )
            conn.close()
            return

        try:
            cur.execute("DELETE FROM Lecturers WHERE lecturer_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "Lecturer deleted.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_lecturers()
