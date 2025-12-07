import tkinter as tk
from tkinter import messagebox
from db import get_connection


def clear_tree(tree):
    # Clear all items from a treeview
    for row in tree.get_children():
        tree.delete(row)


def clear_entry_fields(*entries):
    # Clear all entry fields
    for entry in entries:
        if hasattr(entry, 'delete'):
            entry.delete(0, tk.END)
        elif hasattr(entry, 'set'):  # For comboboxes
            entry.set('')


def execute_db_operation(operation_func, success_message, *args):
    # Execute a database operation
    try:
        operation_func(*args)
        messagebox.showinfo("Success", success_message)
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False


def validate_required_fields(field_dict):
    # Validate for all required fields to have values
    empty_fields = [name for name, value in field_dict.items() if not str(value).strip()]
    
    if empty_fields:
        messagebox.showerror("Error", f"The following fields are required: {', '.join(empty_fields)}")
        return False
    
    return True


def create_button_frame(parent, buttons_config):
    # Create standardized button frames
    btn_frame = tk.Frame(parent)
    btn_frame.pack(pady=10)
    
    for i, (text, command, width) in enumerate(buttons_config):
        tk.Button(
            btn_frame, 
            text=text, 
            width=width, 
            command=command
        ).grid(row=0, column=i, padx=5)
    
    return btn_frame


def setup_treeview_columns(tree, columns_config):
    # Set up treeview columns with headers and widths
    for col_id, header, width in columns_config:
        tree.heading(col_id, text=header)
        if width:
            tree.column(col_id, width=width)


def check_foreign_key_constraints(table, id_column, id_value, constraint_checks):
    # Check foreign key constraints before deletion
    conn = get_connection()
    cur = conn.cursor()
    
    try:
        for check_table, check_column, error_template in constraint_checks:
            cur.execute(f"SELECT COUNT(*) FROM {check_table} WHERE {check_column} = %s", (id_value,))
            count = cur.fetchone()[0]
            
            if count > 0:
                messagebox.showerror(
                    "Deletion Not Allowed", 
                    error_template.format(count=count)
                )
                conn.close()
                return False
        
        conn.close()
        return True
        
    except Exception as e:
        messagebox.showerror("Error", f"Error checking constraints: {str(e)}")
        conn.close()
        return False