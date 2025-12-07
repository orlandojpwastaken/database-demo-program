import tkinter as tk
from tkinter import ttk, messagebox
from forms.students import StudentsForm
from forms.lecturers import LecturersForm
from forms.courses import CoursesForm
from forms.enrollments import EnrollmentsForm
from forms.enrollment_details_view import EnrollmentDetailsView

class MainApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Campus Management System')
        self.root.geometry('900x700')
        
        # Title
        self.title_label = tk.Label(
            self.root,
            text='Campus Management System',
            font=('Arial', 18, 'bold'),
            pady=10
        )
        self.title_label.pack()
        
        # Create main menu frame
        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(expand=True)
        
        # Create content frame (hidden initially)
        self.content_frame = tk.Frame(self.root)
        
        self.create_main_menu()
        self.current_form = None
        
    def create_main_menu(self):
        # Clear menu frame
        for widget in self.menu_frame.winfo_children():
            widget.destroy()
            
        # Menu buttons
        button_frame = tk.Frame(self.menu_frame)
        button_frame.pack(expand=True)
        
        button_style = {
            'width': 20,
            'height': 2,
            'font': ('Arial', 12)
        }
        
        tk.Button(
            button_frame,
            text='Manage Students',
            command=self.open_students,
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            button_frame,
            text='Manage Lecturers',
            command=self.open_lecturers,
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            button_frame,
            text='Manage Courses',
            command=self.open_courses,
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            button_frame,
            text='Manage Enrollments',
            command=self.open_enrollments,
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            button_frame,
            text='View Enrollment Details',
            command=self.view_enrollment_details,
            **button_style
        ).pack(pady=10)
    
    def show_form_in_main_window(self, form_class):
        # Hide menu and show content
        self.menu_frame.pack_forget()
        self.content_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Clear content frame
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Add back button
        back_btn = tk.Button(
            self.content_frame,
            text='← Back to Main Menu',
            command=self.show_main_menu,
            font=('Arial', 10)
        )
        back_btn.pack(anchor='nw', pady=5)
        
        # Add section title
        section_names = {
            StudentsForm: "Students Management",
            LecturersForm: "Lecturers Management", 
            CoursesForm: "Courses Management",
            EnrollmentsForm: "Enrollments Management",
            EnrollmentDetailsView: "Enrollment Details View"
        }
        
        title = section_names.get(form_class, "Management")
        section_title = tk.Label(
            self.content_frame,
            text=title,
            font=('Arial', 16, 'bold')
        )
        section_title.pack(pady=5)
        
        # Create form inside main window
        self.current_form = form_class(self.content_frame, embedded=True)
    
    def show_main_menu(self):
        # Hide content and show menu
        self.content_frame.pack_forget()
        self.menu_frame.pack(expand=True)
        self.current_form = None
        
    def open_students(self):
        self.show_form_in_main_window(StudentsForm)
        
    def open_lecturers(self):
        self.show_form_in_main_window(LecturersForm)
        
    def open_courses(self):
        self.show_form_in_main_window(CoursesForm)
        
    def open_enrollments(self):
        self.show_form_in_main_window(EnrollmentsForm)
        
    def view_enrollment_details(self):
        self.show_form_in_main_window(EnrollmentDetailsView)

        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = MainApp()
    app.run()
