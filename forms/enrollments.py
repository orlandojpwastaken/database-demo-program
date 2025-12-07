import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection

class EnrollmentsForm:
    def __init__(self, master, embedded=False):
        if embedded:
            # Use the provided frame directly
            self.win = master
        else:
            # Create new window
            self.win = tk.Toplevel(master)
            self.win.title("Manage Enrollments")
            self.win.geometry("700x500")

        # Table 
        self.tree = ttk.Treeview(
            self.win,
            columns=("id", "student", "course", "grade", "semester"),
            show="headings"
        )
        self.tree.heading("id", text="Enroll ID")
        self.tree.heading("student", text="Student")
        self.tree.heading("course", text="Course")
        self.tree.heading("grade", text="Grade")
        self.tree.heading("semester", text="Semester")
        
        self.tree.column("id", width=80)
        self.tree.column("student", width=150)
        self.tree.column("course", width=150)
        self.tree.column("grade", width=60)
        self.tree.column("semester", width=100)
        
        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Entry form
        form = tk.Frame(self.win)
        form.pack(pady=10)

        tk.Label(form, text="Student").grid(row=0, column=0, sticky="e")
        tk.Label(form, text="Course").grid(row=1, column=0, sticky="e")
        tk.Label(form, text="Grade").grid(row=2, column=0, sticky="e")
        tk.Label(form, text="Semester").grid(row=3, column=0, sticky="e")

        self.student_combo = ttk.Combobox(form, state="readonly", width=40)
        self.student_combo.grid(row=0, column=1)

        self.course_combo = ttk.Combobox(form, state="readonly", width=40)
        self.course_combo.grid(row=1, column=1)

        self.grade_entry = tk.Entry(form)
        self.grade_entry.grid(row=2, column=1)

        self.semester_entry = tk.Entry(form)
        self.semester_entry.grid(row=3, column=1)

        self.selected_enrollment_id = None

        self.load_student_list()
        self.load_course_list()

        # Buttons
        btns = tk.Frame(self.win)
        btns.pack(pady=10)

        tk.Button(btns, text="Add", width=10, command=self.add_enrollment).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Update", width=10, command=self.update_enrollment).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Delete", width=10, command=self.delete_enrollment).grid(row=0, column=2, padx=5)
        tk.Button(btns, text="Clear", width=10, command=self.clear_fields).grid(row=0, column=3, padx=5)
        tk.Button(btns, text="Refresh", width=10, command=self.load_enrollments).grid(row=0, column=4, padx=5)

        self.load_enrollments()

    def clear_fields(self):
        # Clear all entry fields
        self.student_combo.set('')
        self.course_combo.set('')
        self.grade_entry.delete(0, tk.END)
        self.semester_entry.delete(0, tk.END)
        self.selected_enrollment_id = None

    # Load student combobox
    def load_student_list(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT student_id, name FROM Students")
        rows = cur.fetchall()
        conn.close()

        self.student_map = {f"{sid} - {name}": sid for sid, name in rows}
        self.student_combo["values"] = list(self.student_map.keys())

    # Load course combobox
    def load_course_list(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT course_id, course_name FROM Courses")
        rows = cur.fetchall()
        conn.close()

        self.course_map = {f"{cid} - {cname}": cid for cid, cname in rows}
        self.course_combo["values"] = list(self.course_map.keys())

    # Load table
    def load_enrollments(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT e.enrollment_id, s.name, c.course_name, e.grade, e.semester
            FROM Enrollments e
            JOIN Students s ON e.student_id = s.student_id
            JOIN Courses c ON e.course_id = c.course_id
        """)
        rows = cur.fetchall()
        conn.close()

        for r in rows:
            self.tree.insert("", tk.END, values=r)

    # Insertion
    def add_enrollment(self):
        student_display = self.student_combo.get()
        course_display = self.course_combo.get()
        grade = self.grade_entry.get()
        semester = self.semester_entry.get()

        if "" in (student_display, course_display):
            messagebox.showerror("Error", "Student and Course are required.")
            return

        student_id = self.student_map[student_display]
        course_id = self.course_map[course_display]

        conn = get_connection()
        cur = conn.cursor()

        # Prevent duplicate enrollment
        cur.execute(
            "SELECT * FROM Enrollments WHERE student_id=%s AND course_id=%s",
            (student_id, course_id)
        )
        if cur.fetchone():
            messagebox.showerror("Error", "This student is already enrolled in this course.")
            conn.close()
            return

        try:
            cur.execute(
                "INSERT INTO Enrollments (student_id, course_id, grade, semester) VALUES (%s, %s, %s, %s)",
                (student_id, course_id, grade, semester)
            )
            conn.commit()
            messagebox.showinfo("Success", "Enrollment added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_enrollments()

    # Selection
    def on_row_select(self, e):
        selected = self.tree.focus()
        if not selected:
            return

        values = self.tree.item(selected, "values")
        self.selected_enrollment_id = values[0]

        student_name = values[1]
        course_name = values[2]
        grade = values[3] if len(values) > 3 else ""
        semester = values[4] if len(values) > 4 else ""

        self.clear_fields()
        
        # Set student combobox
        for key, sid in self.student_map.items():
            if key.endswith(student_name):
                self.student_combo.set(key)
                break

        # Set course combobox
        for key, cid in self.course_map.items():
            if key.endswith(course_name):
                self.course_combo.set(key)
                break

        # Set grade and semester
        self.grade_entry.insert(0, grade)
        self.semester_entry.insert(0, semester)

    # Updating info
    def update_enrollment(self):
        if not self.selected_enrollment_id:
            messagebox.showerror("Error", "Select an enrollment first.")
            return

        student_display = self.student_combo.get()
        course_display = self.course_combo.get()
        grade = self.grade_entry.get()
        semester = self.semester_entry.get()

        student_id = self.student_map[student_display]
        course_id = self.course_map[course_display]

        conn = get_connection()
        cur = conn.cursor()

        # prevent duplicates
        cur.execute(
            "SELECT enrollment_id FROM Enrollments WHERE student_id=%s AND course_id=%s",
            (student_id, course_id)
        )
        existing = cur.fetchone()
        if existing and existing[0] != self.selected_enrollment_id:
            messagebox.showerror("Error", "Duplicate enrollment.")
            conn.close()
            return

        try:
            cur.execute(
                "UPDATE Enrollments SET student_id=%s, course_id=%s, grade=%s, semester=%s WHERE enrollment_id=%s",
                (student_id, course_id, grade, semester, self.selected_enrollment_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "Enrollment updated.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_enrollments()

    # Deletion
    def delete_enrollment(self):
        if not self.selected_enrollment_id:
            messagebox.showerror("Error", "Select an enrollment first.")
            return

        conn = get_connection()
        cur = conn.cursor()
        
        try:
            cur.execute("DELETE FROM Enrollments WHERE enrollment_id=%s", (self.selected_enrollment_id,))
            conn.commit()
            messagebox.showinfo("Success", "Enrollment deleted.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        
        conn.close()
        self.load_enrollments()
