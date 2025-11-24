from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime

# ========== MySQL DATABASE CONNECTION ==========
# TO USE MYSQL, UNCOMMENT THESE IMPORTS AND ADD YOUR CREDENTIALS BELOW
# pip install mysql-connector-python
# OR
# pip install PyMySQL

import mysql.connector 
from mysql.connector import Error

# ========== MYSQL CONNECTION CONFIGURATION ==========
# TODO: Update these with your MySQL server details
MYSQL_CONFIG = {
    "host": "localhost",           # Your MySQL server address
    "port": 3306,                  # Your MySQL server port
    "user": "root",                # Your MySQL username
    "password": "anshu25",        # Your MySQL password
    "database": "employee_db"     # Your database name (create this first in MySQL)
}

# Function to get MySQL connection
def get_mysql_connection():
    """
    Establish connection to MySQL database.
    USAGE IN YOUR FUNCTIONS:
    try:
        conn = get_mysql_connection()
        cursor = conn.cursor()
        # Your SQL query here
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
    except Error as e:
        messagebox.showerror("DB Error", str(e))
    """
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        if conn.is_connected():
            return conn
        else:
            messagebox.showerror("Connection Error", "Failed to connect to MySQL: unknown error")
            return None
    except Error as e:
        messagebox.showerror("Connection Error", f"Failed to connect to MySQL: {e}")
        return None

class employee:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management System")
        self.root.geometry("1350x750+0+0")
        self.root.resizable(False, False)
        
        # In-memory records (SQL removed per request)
        self.records = []
        
        # ========== Title Frame ==========
        title_frame = Frame(self.root, bg="white", height=70)
        title_frame.place(x=0, y=0, width=1350, height=70)
        
        lbl_title = Label(title_frame, text="Employee Management System", font=("times new roman", 25, "bold"), bg="white", fg="#003366")
        lbl_title.pack(pady=10)
        
        # Background color
        self.bg_color = "#E8F4F8"
        
        # Main container frame
        main_frame = Frame(self.root, bg=self.bg_color)
        main_frame.place(x=0, y=70, width=1350, height=680)
        
        # ========== Left Side - Employee Information Form ==========
        left_frame = LabelFrame(main_frame, text="Employee Information", font=("times new roman", 12, "bold"), bg=self.bg_color, fg="#003366", padx=20, pady=20)
        left_frame.place(x=10, y=10, width=900, height=380)
        # Make columns uniform: col0 (label), col1 (input), col2 (label), col3 (input)
        left_frame.grid_columnconfigure(0, weight=0, minsize=110)  # label column
        left_frame.grid_columnconfigure(1, weight=1, minsize=150)  # input column
        left_frame.grid_columnconfigure(2, weight=0, minsize=110)  # label column
        left_frame.grid_columnconfigure(3, weight=1, minsize=150)  # input column
        
        # Row 1: Name and Email
        Label(left_frame, text="Name:", font=("arial", 10), bg=self.bg_color).grid(row=0, column=0, sticky="w", padx=5, pady=8)
        self.txt_name = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_name.grid(row=0, column=1, padx=5, pady=8, sticky="ew")
        
        Label(left_frame, text="Email:", font=("arial", 10), bg=self.bg_color).grid(row=0, column=2, sticky="w", padx=5, pady=8)
        self.txt_email = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_email.grid(row=0, column=3, padx=5, pady=8, sticky="ew")
        
        # Row 2: Gender and Phone No
        Label(left_frame, text="Gender:", font=("arial", 10), bg=self.bg_color).grid(row=1, column=0, sticky="w", padx=5, pady=8)
        self.combo_gender = ttk.Combobox(left_frame, font=("arial", 10), width=15, state="readonly", values=["Male", "Female", "Other"])
        self.combo_gender.grid(row=1, column=1, padx=5, pady=8, sticky="ew")
        
        Label(left_frame, text="Phone No:", font=("arial", 10), bg=self.bg_color).grid(row=1, column=2, sticky="w", padx=5, pady=8)
        self.txt_phone = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_phone.grid(row=1, column=3, padx=5, pady=8, sticky="ew")
        
        # Row 3: DOB and Country
        Label(left_frame, text="Date of Birth:", font=("arial", 10), bg=self.bg_color).grid(row=2, column=0, sticky="w", padx=5, pady=8)
        self.txt_dob = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_dob.grid(row=2, column=1, padx=5, pady=8, sticky="ew")

        Label(left_frame, text="Country:", font=("arial", 10), bg=self.bg_color).grid(row=2, column=2, sticky="w", padx=5, pady=8)
        self.txt_country = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_country.grid(row=2, column=3, padx=5, pady=8, sticky="ew")
        
        # Row 4: Department and Designation
        Label(left_frame, text="Department:", font=("arial", 10), bg=self.bg_color).grid(row=3, column=0, sticky="w", padx=5, pady=8)
        self.combo_dept = ttk.Combobox(left_frame, font=("arial", 10), width=15, state="readonly", values=["IT", "HR", "Finance", "Sales", "Marketing", "Operations"])
        self.combo_dept.grid(row=3, column=1, padx=5, pady=8, sticky="ew")
        
        Label(left_frame, text="Designation:", font=("arial", 10), bg=self.bg_color).grid(row=3, column=2, sticky="w", padx=5, pady=8)
        self.combo_desig = ttk.Combobox(left_frame, font=("arial", 10), width=15, state="readonly", values=["Manager", "Developer", "Designer", "Analyst", "Executive", "Intern"])
        self.combo_desig.grid(row=3, column=3, padx=5, pady=8, sticky="ew")
        
        # Row 5: DOJ and Married Status
        Label(left_frame, text="Date of Joining:", font=("arial", 10), bg=self.bg_color).grid(row=4, column=0, sticky="w", padx=5, pady=8)
        self.txt_doj = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_doj.grid(row=4, column=1, padx=5, pady=8, sticky="ew")
        
        Label(left_frame, text="Marital Status:", font=("arial", 10), bg=self.bg_color).grid(row=4, column=2, sticky="w", padx=5, pady=8)
        self.combo_marital = ttk.Combobox(left_frame, font=("arial", 10), width=15, state="readonly", values=["Single", "Married", "Divorced", "Widowed"])
        self.combo_marital.grid(row=4, column=3, padx=5, pady=8, sticky="ew")
        
        # Row 6: Address
        Label(left_frame, text="Address:", font=("arial", 10), bg=self.bg_color).grid(row=5, column=0, sticky="nw", padx=5, pady=8)
        # address aligned to span the right side of the form
        self.txt_address = Entry(left_frame, font=("arial", 10), width=60, relief=SUNKEN, bd=2)
        self.txt_address.grid(row=5, column=1, columnspan=3, padx=5, pady=8, sticky="ew")
        
        # Row 7: Aadhar Card and Salary
        Label(left_frame, text="Aadhar Card:", font=("arial", 10), bg=self.bg_color).grid(row=6, column=0, sticky="w", padx=5, pady=8)
        self.txt_aadhar = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_aadhar.grid(row=6, column=1, padx=5, pady=8, sticky="ew")
        
        Label(left_frame, text="Salary:", font=("arial", 10), bg=self.bg_color).grid(row=6, column=2, sticky="w", padx=5, pady=8)
        self.txt_salary = Entry(left_frame, font=("arial", 10), width=18, relief=SUNKEN, bd=2)
        self.txt_salary.grid(row=6, column=3, padx=5, pady=8, sticky="ew")
        
        # ========== Right Side - Action Buttons ==========
        button_frame = LabelFrame(main_frame, text="Actions", font=("times new roman", 12, "bold"), bg=self.bg_color, fg="#003366", padx=20, pady=20)
        button_frame.place(x=920, y=10, width=420, height=380)
        # ensure the single column stretches and centers buttons
        button_frame.grid_columnconfigure(0, weight=1)
        
        self.btn_save = Button(button_frame, text="Save", font=("arial", 12, "bold"), bg="#4CAF50", fg="white", width=15, cursor="hand2", command=self.save_employee)
        self.btn_save.grid(row=0, column=0, pady=15, padx=10)
        
        self.btn_update = Button(button_frame, text="Update", font=("arial", 12, "bold"), bg="#2196F3", fg="white", width=15, cursor="hand2", command=self.update_employee)
        self.btn_update.grid(row=1, column=0, pady=15, padx=10)
        
        self.btn_delete = Button(button_frame, text="Delete", font=("arial", 12, "bold"), bg="#f44336", fg="white", width=15, cursor="hand2", command=self.delete_employee)
        self.btn_delete.grid(row=2, column=0, pady=15, padx=10)
        
        self.btn_reset = Button(button_frame, text="Reset", font=("arial", 12, "bold"), bg="#FF9800", fg="white", width=15, cursor="hand2", command=self.reset_fields)
        self.btn_reset.grid(row=3, column=0, pady=15, padx=10)

        # ========== Search controls inside Actions (compact) ==========
        search_box = Frame(button_frame, bg=self.bg_color)
        search_box.grid(row=4, column=0, pady=6)
        search_box.grid_columnconfigure(0, weight=0)
        search_box.grid_columnconfigure(1, weight=0)
        search_box.grid_columnconfigure(2, weight=1)
        search_box.grid_columnconfigure(3, weight=0)
        search_box.grid_columnconfigure(4, weight=0)

        Label(search_box, text="Search By:", font=("arial", 9), bg=self.bg_color).grid(row=0, column=0, padx=2)
        self.combo_search = ttk.Combobox(search_box, font=("arial", 9), width=10, state="readonly", values=["Name", "Email", "Phone", "Aadhar", "Department", "Designation"])
        self.combo_search.grid(row=0, column=1, padx=2)

        self.txt_search = Entry(search_box, font=("arial", 9), width=18, relief=SUNKEN, bd=1)
        self.txt_search.grid(row=0, column=2, padx=4)

        self.btn_search = Button(search_box, text="Search", font=("arial", 9, "bold"), bg="#2196F3", fg="white", width=8, cursor="hand2", command=self.search_data)
        self.btn_search.grid(row=0, column=3, padx=3)

        self.btn_showall = Button(search_box, text="All", font=("arial", 9, "bold"), bg="#9E9E9E", fg="white", width=6, cursor="hand2", command=self.show_all)
        self.btn_showall.grid(row=0, column=4, padx=3)

        

        # ========== Bottom - Data Display Table ==========
        table_frame = LabelFrame(self.root, text="Employee Records", font=("times new roman", 12, "bold"), bg="#f0f0f0", padx=10, pady=10)
        table_frame.place(x=10, y=460, width=1330, height=280)
        
        # Scrollbar
        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        # Treeview
        self.tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Email", "Gender", "Phone", "DOB", "Country", "Department", "Designation", "DOJ", "Marital", "Address", "Aadhar", "Salary"), 
                                 height=10, yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        
        scroll_x.config(command=self.tree.xview)
        scroll_y.config(command=self.tree.yview)
        
        self.tree.heading("#0", text="")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Gender", text="Gender")
        self.tree.heading("Phone", text="Phone")
        self.tree.heading("DOB", text="DOB")
        self.tree.heading("Country", text="Country")
        self.tree.heading("Department", text="Department")
        self.tree.heading("Designation", text="Designation")
        self.tree.heading("DOJ", text="DOJ")
        self.tree.heading("Marital", text="Marital")
        self.tree.heading("Address", text="Address")
        self.tree.heading("Aadhar", text="Aadhar")
        self.tree.heading("Salary", text="Salary")
        
        self.tree.column("#0", width=0)
        self.tree.column("ID", width=30)
        self.tree.column("Name", width=80)
        self.tree.column("Email", width=100)
        self.tree.column("Gender", width=60)
        self.tree.column("Phone", width=80)
        self.tree.column("DOB", width=80)
        self.tree.column("Country", width=70)
        self.tree.column("Department", width=80)
        self.tree.column("Designation", width=80)
        self.tree.column("DOJ", width=80)
        self.tree.column("Marital", width=70)
        self.tree.column("Address", width=70)
        self.tree.column("Aadhar", width=80)
        self.tree.column("Salary", width=80)
        
        self.tree.pack(fill=BOTH, expand=True)
        
        # Bind click event to populate form
        self.tree.bind("<ButtonRelease-1>", self.on_record_select)
        
        self.load_data()
    
    # ========== Database Functions ==========
    # NOTE: SQLite/database code removed — using in-memory `self.records` instead.
    
    # ========== Form Functions ==========
    def save_employee(self):
        """
        Save new employee to MySQL database.
        Replaces the previous in-memory append with an INSERT.
        If you want to keep the in-memory fallback, see the commented block below.
        """
        if not self.validate_fields():
            messagebox.showerror("Error", "Please fill all fields!")
            return

        try:
            conn = get_mysql_connection()
            if not conn:
                return
            cursor = conn.cursor()
            sql = ("INSERT INTO employees (name, email, gender, phone, dob, country, department, designation, doj, marital_status, address, aadhar, salary) "
                   "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)")
            values = (
                self.txt_name.get(),
                self.txt_email.get(),
                self.combo_gender.get(),
                self.txt_phone.get(),
                self.txt_dob.get(),
                self.txt_country.get(),
                self.combo_dept.get(),
                self.combo_desig.get(),
                self.txt_doj.get(),
                self.combo_marital.get(),
                self.txt_address.get(),
                self.txt_aadhar.get(),
                self.txt_salary.get()
            )
            cursor.execute(sql, values)
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Success", "Employee saved to database.")
            self.load_data()
            self.reset_fields()
        except Error as e:
            messagebox.showerror("Database Error", str(e))

        # --- In-memory fallback for reference (commented) ---
        # next_id = 1
        # if self.records:
        #     next_id = max(r[0] for r in self.records) + 1
        # record = (next_id, self.txt_name.get(), self.txt_email.get(), self.combo_gender.get(), self.txt_phone.get(), self.txt_dob.get(), self.txt_country.get(), self.combo_dept.get(), self.combo_desig.get(), self.txt_doj.get(), self.combo_marital.get(), self.txt_address.get(), self.txt_aadhar.get(), self.txt_salary.get())
        # self.records.append(record)
        # self.tree.insert("", END, values=record)
    
    def update_employee(self):
        """
        Update selected employee in MySQL database.
        Replaces the previous in-memory update with an UPDATE statement.
        """
        if not self.validate_fields():
            messagebox.showerror("Error", "Please fill all fields!")
            return

        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an employee to update!")
            return

        emp_id = self.tree.item(selected[0])['values'][0]
        try:
            conn = get_mysql_connection()
            if not conn:
                return
            cursor = conn.cursor()
            sql = ("UPDATE employees SET name=%s, email=%s, gender=%s, phone=%s, dob=%s, country=%s, department=%s, designation=%s, doj=%s, marital_status=%s, address=%s, aadhar=%s, salary=%s WHERE id=%s")
            values = (
                self.txt_name.get(),
                self.txt_email.get(),
                self.combo_gender.get(),
                self.txt_phone.get(),
                self.txt_dob.get(),
                self.txt_country.get(),
                self.combo_dept.get(),
                self.combo_desig.get(),
                self.txt_doj.get(),
                self.combo_marital.get(),
                self.txt_address.get(),
                self.txt_aadhar.get(),
                self.txt_salary.get(),
                emp_id
            )
            cursor.execute(sql, values)
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Success", "Employee updated in database.")
            self.load_data()
            self.reset_fields()
        except Error as e:
            messagebox.showerror("Database Error", str(e))

        # --- In-memory fallback (commented) ---
        # for i, r in enumerate(self.records):
        #     if r[0] == emp_id:
        #         newrec = (emp_id, self.txt_name.get(), self.txt_email.get(), self.combo_gender.get(), self.txt_phone.get(), self.txt_dob.get(), self.txt_country.get(), self.combo_dept.get(), self.combo_desig.get(), self.txt_doj.get(), self.combo_marital.get(), self.txt_address.get(), self.txt_aadhar.get(), self.txt_salary.get())
        #         self.records[i] = newrec
        #         self.tree.item(selected[0], values=newrec)
        #         messagebox.showinfo("Success", "Employee updated (in-memory).")
        #         self.reset_fields()
        #         return

        # messagebox.showerror("Error", "Selected employee not found in memory.")
    
    def delete_employee(self):
        """
        Delete selected employee from MySQL database.
        Replaces in-memory deletion with a DELETE statement.
        """
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an employee to delete!")
            return

        if messagebox.askyesno("Confirm", "Are you sure you want to delete this employee?"):
            emp_id = self.tree.item(selected[0])['values'][0]
            try:
                conn = get_mysql_connection()
                if not conn:
                    return
                cursor = conn.cursor()
                sql = "DELETE FROM employees WHERE id=%s"
                cursor.execute(sql, (emp_id,))
                conn.commit()
                cursor.close()
                conn.close()
                messagebox.showinfo("Success", "Employee deleted from database.")
                self.load_data()
                self.reset_fields()
            except Error as e:
                messagebox.showerror("Database Error", str(e))

            # --- In-memory fallback (commented) ---
            # self.records = [r for r in self.records if r[0] != emp_id]
            # self.tree.delete(selected[0])
            # messagebox.showinfo("Success", "Employee deleted (in-memory).")
            # self.reset_fields()
    
    def reset_fields(self):
        """Clear all input fields"""
        self.txt_name.delete(0, END)
        self.txt_email.delete(0, END)
        self.combo_gender.set("")
        self.txt_phone.delete(0, END)
        self.txt_dob.delete(0, END)
        self.txt_country.delete(0, END)
        self.combo_dept.set("")
        self.combo_desig.set("")
        self.txt_doj.delete(0, END)
        self.combo_marital.set("")
        self.txt_address.delete(0, END)
        self.txt_aadhar.delete(0, END)
        self.txt_salary.delete(0, END)
        self.tree.selection_remove(self.tree.selection())
    
    def validate_fields(self):
        """Validate that all fields are filled"""
        return (self.txt_name.get() and self.txt_email.get() and self.combo_gender.get() and 
                self.txt_phone.get() and self.txt_dob.get() and self.txt_country.get() and 
                self.combo_dept.get() and self.combo_desig.get() and self.txt_doj.get() and 
                self.combo_marital.get() and self.txt_address.get() and self.txt_aadhar.get() and self.txt_salary.get())
    
    def load_data(self):
        """
        Load all employees from the MySQL database into the table.
        Replaces the in-memory listing with a SELECT query.
        """
        try:
            self.tree.delete(*self.tree.get_children())
            conn = get_mysql_connection()
            if not conn:
                return
            cursor = conn.cursor()
            sql = "SELECT id, name, email, gender, phone, dob, country, department, designation, doj, marital_status, address, aadhar, salary FROM employees"
            cursor.execute(sql)
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", END, values=row)
            cursor.close()
            conn.close()
        except Error as e:
            messagebox.showerror("Database Error", str(e))

        # --- In-memory fallback (commented) ---
        # self.tree.delete(*self.tree.get_children())
        # for row in self.records:
        #     self.tree.insert("", END, values=row)

    def search_data(self):
        """
        Search employees in the MySQL database using selected field and text.
        Replaces the in-memory search with a SELECT WHERE ... LIKE query.
        """
        search_by = self.combo_search.get()
        text = self.txt_search.get().strip()

        if not search_by:
            messagebox.showerror("Error", "Please select a Search By field")
            return
        if not text:
            messagebox.showerror("Error", "Please enter search text")
            return

        # map search field to database column
        field_mapping = {
            "Name": "name",
            "Email": "email",
            "Phone": "phone",
            "Aadhar": "aadhar",
            "Department": "department",
            "Designation": "designation"
        }

        column = field_mapping.get(search_by)
        if not column:
            messagebox.showerror("Error", "Unsupported search field")
            return

        try:
            self.tree.delete(*self.tree.get_children())
            conn = get_mysql_connection()
            if not conn:
                return
            cursor = conn.cursor()
            sql = f"SELECT id, name, email, gender, phone, dob, country, department, designation, doj, marital_status, address, aadhar, salary FROM employees WHERE {column} LIKE %s"
            cursor.execute(sql, (f"%{text}%",))
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", END, values=row)
            cursor.close()
            conn.close()
        except Error as e:
            messagebox.showerror("Database Error", str(e))

        # --- In-memory fallback (commented) ---
        # field_index = {"Name":1, "Email":2, "Phone":4, "Aadhar":12, "Department":7, "Designation":8}.get(search_by)
        # matches = [r for r in self.records if text.lower() in (str(r[field_index]) or "").lower()]
        # self.tree.delete(*self.tree.get_children())
        # for row in matches:
        #     self.tree.insert("", END, values=row)

    def show_all(self):
        """Clear search and show all records"""
        self.combo_search.set("")
        self.txt_search.delete(0, END)
        self.load_data()
    
    
    def on_record_select(self, event):
        """Populate form fields when record is selected in table"""
        selected = self.tree.selection()
        if not selected:
            return
        
        values = self.tree.item(selected[0])['values']
        
        self.txt_name.delete(0, END)
        self.txt_name.insert(0, values[1])
        
        self.txt_email.delete(0, END)
        self.txt_email.insert(0, values[2])
        
        self.combo_gender.set(values[3])
        
        self.txt_phone.delete(0, END)
        self.txt_phone.insert(0, values[4])
        
        self.txt_dob.delete(0, END)
        self.txt_dob.insert(0, values[5])
        
        self.txt_country.delete(0, END)
        self.txt_country.insert(0, values[6])
        
        self.combo_dept.set(values[7])
        self.combo_desig.set(values[8])
        
        self.txt_doj.delete(0, END)
        self.txt_doj.insert(0, values[9])
        
        self.combo_marital.set(values[10])
        
        self.txt_address.delete(0, END)
        self.txt_address.insert(0, values[11])
        
        self.txt_aadhar.delete(0, END)
        self.txt_aadhar.insert(0, values[12])
        
        self.txt_salary.delete(0, END)
        self.txt_salary.insert(0, values[13])


if __name__ == "__main__":
    root = Tk()
    obj = employee(root)
    root.mainloop()