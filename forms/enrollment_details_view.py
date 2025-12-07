import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection

class EnrollmentDetailsView:
    def __init__(self, parent_frame, embedded=False):
        self.parent_frame = parent_frame
        self.embedded = embedded
        self.setup_view()
        
    def setup_view(self):
        # Create search/filter section
        search_frame = tk.Frame(self.parent_frame)
        search_frame.pack(fill='x', pady=5, padx=10)
        
        # Add simple filter label
        filter_label = tk.Label(search_frame, text="Filter:", font=('Arial', 10))
        filter_label.pack(anchor='w')
        
        # First row of search options
        search_row1 = tk.Frame(search_frame)
        search_row1.pack(fill='x', pady=2)
        
        tk.Label(search_row1, text="Student Name:").grid(row=0, column=0, sticky='w', padx=5)
        self.search_student = tk.Entry(search_row1, width=15)
        self.search_student.grid(row=0, column=1, padx=5)
        
        tk.Label(search_row1, text="Course Name:").grid(row=0, column=2, sticky='w', padx=5)
        self.search_course = tk.Entry(search_row1, width=15)
        self.search_course.grid(row=0, column=3, padx=5)
        
        tk.Label(search_row1, text="Lecturer:").grid(row=0, column=4, sticky='w', padx=5)
        self.search_lecturer = tk.Entry(search_row1, width=15)
        self.search_lecturer.grid(row=0, column=5, padx=5)
        
        # Second row of search options
        search_row2 = tk.Frame(search_frame)
        search_row2.pack(fill='x', pady=2)
        
        tk.Label(search_row2, text="Grade:").grid(row=0, column=0, sticky='w', padx=5)
        self.search_grade = ttk.Combobox(search_row2, width=12, values=['', 'A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'F'])
        self.search_grade.grid(row=0, column=1, padx=5)
        
        tk.Label(search_row2, text="Semester:").grid(row=0, column=2, sticky='w', padx=5)
        self.search_semester = tk.Entry(search_row2, width=15)
        self.search_semester.grid(row=0, column=3, padx=5)
        
        tk.Label(search_row2, text="Min Credits:").grid(row=0, column=4, sticky='w', padx=5)
        self.search_min_credits = tk.Entry(search_row2, width=10)
        self.search_min_credits.grid(row=0, column=5, padx=5)
        
        # Search buttons
        search_buttons = tk.Frame(search_frame)
        search_buttons.pack(pady=5)
        
        tk.Button(search_buttons, text="Search", command=self.search_data, 
                 font=('Arial', 9)).pack(side='left', padx=3)
        tk.Button(search_buttons, text="Clear", command=self.clear_filters, 
                 font=('Arial', 9)).pack(side='left', padx=3)
        tk.Button(search_buttons, text="Show All", command=self.show_all, 
                 font=('Arial', 9)).pack(side='left', padx=3)
        
        # Create the treeview for displaying view data
        columns = ("id", "student", "course", "lecturer", "credits", "grade", "semester")
        
        self.tree = ttk.Treeview(self.parent_frame, columns=columns, show="headings")
        self.tree.pack(fill="both", expand=True, pady=10)
        
        # Set headers
        headers = ["ID", "Student Name", "Course Name", "Lecturer", "Credits", "Grade", "Semester"]
        for col, header in zip(columns, headers):
            self.tree.heading(col, text=header)
            self.tree.column(col, width=120)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(self.parent_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        v_scrollbar.pack(side="right", fill="y")
        
        h_scrollbar = ttk.Scrollbar(self.parent_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        h_scrollbar.pack(side="bottom", fill="x")
        
        # Load initial data
        self.load_data()
        
        # Add refresh button
        refresh_btn = tk.Button(
            self.parent_frame,
            text="Refresh Current View",
            command=self.search_data,
            font=('Arial', 10)
        )
        refresh_btn.pack(pady=10)
        
    def load_data(self, filtered=False):
        # Clear existing data
        for row in self.tree.get_children():
            self.tree.delete(row)
        
        try:
            conn = get_connection()
            cur = conn.cursor()
            
            if filtered:
                # Build filtered query based on search criteria
                query = "SELECT * FROM EnrollmentDetails WHERE 1=1"
                params = []
                
                # Add search conditions
                if self.search_student.get().strip():
                    query += " AND student_name LIKE %s"
                    params.append(f"%{self.search_student.get().strip()}%")
                    
                if self.search_course.get().strip():
                    query += " AND course_name LIKE %s"
                    params.append(f"%{self.search_course.get().strip()}%")
                    
                if self.search_lecturer.get().strip():
                    query += " AND lecturer_name LIKE %s"
                    params.append(f"%{self.search_lecturer.get().strip()}%")
                    
                if self.search_grade.get().strip():
                    query += " AND grade = %s"
                    params.append(self.search_grade.get().strip())
                    
                if self.search_semester.get().strip():
                    query += " AND semester LIKE %s"
                    params.append(f"%{self.search_semester.get().strip()}%")
                    
                if self.search_min_credits.get().strip():
                    try:
                        min_credits = int(self.search_min_credits.get().strip())
                        query += " AND credits >= %s"
                        params.append(min_credits)
                    except ValueError:
                        pass  # Ignore invalid values
                        
                query += " ORDER BY enrollment_id"
                
                if params:
                    cur.execute(query, params)
                else:
                    cur.execute("SELECT * FROM EnrollmentDetails ORDER BY enrollment_id")
            else:
                # Load all data without filtering
                cur.execute("SELECT * FROM EnrollmentDetails ORDER BY enrollment_id")
                
            rows = cur.fetchall()
            conn.close()
            
            # Populate the tree
            for row in rows:
                self.tree.insert("", tk.END, values=row)
                
            # Show status with filter info
            filter_text = "filtered" if filtered else "all"
            messagebox.showinfo("Success", f"Loaded {len(rows)} {filter_text} enrollment records.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load enrollment details: {str(e)}")
            
    def search_data(self):
        self.load_data(filtered=True)
        
    def show_all(self):
        self.load_data(filtered=False)
        
    def clear_filters(self):
        # Clear all search fields
        self.search_student.delete(0, tk.END)
        self.search_course.delete(0, tk.END)
        self.search_lecturer.delete(0, tk.END)
        self.search_grade.set('')
        self.search_semester.delete(0, tk.END)
        self.search_min_credits.delete(0, tk.END)
        
        # Reload all data
        self.load_data(filtered=False)