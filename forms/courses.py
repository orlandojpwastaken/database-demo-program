import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection

class CoursesForm:
    def __init__(self, master, embedded=False):
        if embedded:
            # Use provided frame directly
            self.win = master
        else:
            # Create new window
            self.win = tk.Toplevel(master)
            self.win.title("Manage Courses")
            self.win.geometry("700x500")

        # Table
        self.tree = ttk.Treeview(
            self.win,
            columns=("id", "name", "credits", "lecturer"),
            show="headings"
        )
        self.tree.heading("id", text="Course ID")
        self.tree.heading("name", text="Course Name")
        self.tree.heading("credits", text="Credits")
        self.tree.heading("lecturer", text="Lecturer ID")
        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Entry form
        form = tk.Frame(self.win)
        form.pack(pady=10)

        tk.Label(form, text="Course ID").grid(row=0, column=0, sticky="e")
        tk.Label(form, text="Course Name").grid(row=1, column=0, sticky="e")
        tk.Label(form, text="Credits").grid(row=2, column=0, sticky="e")
        tk.Label(form, text="Lecturer").grid(row=3, column=0, sticky="e")

        self.course_id_entry = tk.Entry(form)
        self.course_name_entry = tk.Entry(form)
        self.credits_entry = tk.Entry(form)

        self.course_id_entry.grid(row=0, column=1)
        self.course_name_entry.grid(row=1, column=1)
        self.credits_entry.grid(row=2, column=1)

        # Lecturer dropdown
        self.lecturer_combo = ttk.Combobox(form, state="readonly")
        self.lecturer_combo.grid(row=3, column=1)

        self.load_lecturer_list()

        self.selected_id = None

        # Buttons
        btns = tk.Frame(self.win)
        btns.pack(pady=10)

        tk.Button(btns, text="Add", width=10, command=self.add_course).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Update", width=10, command=self.update_course).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Delete", width=10, command=self.delete_course).grid(row=0, column=2, padx=5)
        tk.Button(btns, text="Clear", width=10, command=self.clear_fields).grid(row=0, column=3, padx=5)
        tk.Button(btns, text="Refresh", width=10, command=self.load_courses).grid(row=0, column=4, padx=5)

        self.load_courses()

    def clear_fields(self):
        # Clear all entry fields
        self.course_id_entry.delete(0, tk.END)
        self.course_name_entry.delete(0, tk.END)
        self.credits_entry.delete(0, tk.END)
        self.lecturer_combo.set('')
        self.selected_id = None

    # Load table
    def load_courses(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT course_id, course_name, credits, lecturer_id FROM Courses")
        rows = cur.fetchall()
        conn.close()

        for r in rows:
            self.tree.insert("", tk.END, values=r)

    # Load combobox
    def load_lecturer_list(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT lecturer_id, name FROM Lecturers")
        data = cur.fetchall()
        conn.close()

        # Show "id - name"
        self.lecturer_map = {f"{lid} - {name}": lid for lid, name in data}
        self.lecturer_combo["values"] = list(self.lecturer_map.keys())

    # Insertion
    def add_course(self):
        cid = self.course_id_entry.get()
        cname = self.course_name_entry.get()
        credits = self.credits_entry.get()
        lecturer_display = self.lecturer_combo.get()

        if "" in (cid, cname, credits, lecturer_display):
            messagebox.showerror("Error", "All fields are required.")
            return

        lecturer_id = self.lecturer_map[lecturer_display]

        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO Courses (course_id, course_name, credits, lecturer_id) VALUES (%s, %s, %s, %s)",
                (cid, cname, credits, lecturer_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "Course added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

        conn.close()
        self.load_courses()

    # Selection
    def on_row_select(self, event):
        selected = self.tree.focus()
        if not selected:
            return

        values = self.tree.item(selected, "values")
        self.selected_id = values[0]

        self.clear_fields()
        
        self.course_id_entry.insert(0, values[0])
        self.course_name_entry.insert(0, values[1])
        self.credits_entry.insert(0, values[2])

        # Set lecturer combobox
        for text, lid in self.lecturer_map.items():
            if lid == values[3]:
                self.lecturer_combo.set(text)
                break

    # Updating info
    def update_course(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Select a course first.")
            return

        cid = self.course_id_entry.get()
        cname = self.course_name_entry.get()
        credits = self.credits_entry.get()
        lecturer_display = self.lecturer_combo.get()

        lecturer_id = self.lecturer_map.get(lecturer_display, None)

        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute(
                "UPDATE Courses SET course_name=%s, credits=%s, lecturer_id=%s WHERE course_id=%s",
                (cname, credits, lecturer_id, cid)
            )
            conn.commit()
            messagebox.showinfo("Success", "Course updated.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

        conn.close()
        self.load_courses()

    # Deletion
    def delete_course(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Select a course first.")
            return

        conn = get_connection()
        cur = conn.cursor()

        # Prevent deleting if enrolled students exist
        cur.execute("SELECT * FROM Enrollments WHERE course_id=%s", (self.selected_id,))
        if cur.fetchone():
            messagebox.showerror("Error", "Cannot delete: students are enrolled in this course.")
            conn.close()
            return

        try:
            cur.execute("DELETE FROM Courses WHERE course_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "Course deleted.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

        conn.close()
        self.load_courses()
