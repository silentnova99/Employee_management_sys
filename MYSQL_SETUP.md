# MySQL Connection Guide for Employee Management System

## Step 1: Install MySQL Connector
Open PowerShell and run:
```powershell
pip install mysql-connector-python
```

## Step 2: Create MySQL Database
Open MySQL Workbench or MySQL Command Line and run:
```sql
CREATE DATABASE employee_db;

USE employee_db;

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    gender VARCHAR(20),
    phone VARCHAR(20),
    dob VARCHAR(20),
    country VARCHAR(50),
    department VARCHAR(50),
    designation VARCHAR(50),
    doj VARCHAR(20),
    marital_status VARCHAR(20),
    address VARCHAR(255),
    aadhar VARCHAR(20),
    salary VARCHAR(20)
);
```

## Step 3: Update Your app.py

At the top of `app.py`, uncomment the MySQL import:

```python
import mysql.connector
from mysql.connector import Error
```

## Step 4: Update Connection Credentials

Update `MYSQL_CONFIG` with your actual credentials:

```python
MYSQL_CONFIG = {
    "host": "localhost",              # Your MySQL host (usually localhost)
    "user": "root",                   # Your MySQL username
    "password": "your_mysql_password", # Your MySQL password
    "database": "employee_db"         # Database name you created
}
```

## Step 5: Implement MySQL in Each Function

### SAVE_EMPLOYEE()
Replace the function with:

```python
def save_employee(self):
    if not self.validate_fields():
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        conn = get_mysql_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        sql = "INSERT INTO employees (name, email, gender, phone, dob, country, department, designation, doj, marital_status, address, aadhar, salary) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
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
        messagebox.showinfo("Success", f"Employee saved successfully!")
        cursor.close()
        conn.close()
        
        self.load_data()
        self.reset_fields()
    except Error as e:
        messagebox.showerror("Database Error", str(e))
```

### UPDATE_EMPLOYEE()
Replace the function with:

```python
def update_employee(self):
    if not self.validate_fields():
        messagebox.showerror("Error", "Please fill all fields!")
        return

    selected = self.tree.selection()
    if not selected:
        messagebox.showerror("Error", "Please select an employee to update!")
        return

    try:
        emp_id = self.tree.item(selected[0])['values'][0]
        conn = get_mysql_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        sql = "UPDATE employees SET name=%s, email=%s, gender=%s, phone=%s, dob=%s, country=%s, department=%s, designation=%s, doj=%s, marital_status=%s, address=%s, aadhar=%s, salary=%s WHERE id=%s"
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
        messagebox.showinfo("Success", "Employee updated successfully!")
        cursor.close()
        conn.close()
        
        self.load_data()
        self.reset_fields()
    except Error as e:
        messagebox.showerror("Database Error", str(e))
```

### DELETE_EMPLOYEE()
Replace the function with:

```python
def delete_employee(self):
    selected = self.tree.selection()
    if not selected:
        messagebox.showerror("Error", "Please select an employee to delete!")
        return

    if messagebox.askyesno("Confirm", "Are you sure you want to delete this employee?"):
        try:
            emp_id = self.tree.item(selected[0])['values'][0]
            conn = get_mysql_connection()
            if not conn:
                return
            
            cursor = conn.cursor()
            sql = "DELETE FROM employees WHERE id=%s"
            cursor.execute(sql, (emp_id,))
            conn.commit()
            
            messagebox.showinfo("Success", "Employee deleted successfully!")
            cursor.close()
            conn.close()
            
            self.load_data()
            self.reset_fields()
        except Error as e:
            messagebox.showerror("Database Error", str(e))
```

### LOAD_DATA()
Replace the function with:

```python
def load_data(self):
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
```

### SEARCH_DATA()
Replace the function with:

```python
def search_data(self):
    search_by = self.combo_search.get()
    text = self.txt_search.get().strip()

    if not search_by:
        messagebox.showerror("Error", "Please select a Search By field")
        return
    if not text:
        messagebox.showerror("Error", "Please enter search text")
        return

    # Map search field to database column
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
```

## Step 6: Uncomment get_mysql_connection()

In the `get_mysql_connection()` function, uncomment the MySQL connection code:

```python
def get_mysql_connection():
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        return conn
    except Exception as e:
        messagebox.showerror("Connection Error", f"Failed to connect to MySQL: {e}")
        return None
```

## Testing

1. Make sure MySQL Server is running
2. Run your app:
   ```powershell
   python app.py
   ```
3. Try to Save, Update, Delete, and Search employees

## Troubleshooting

**Error: "No module named 'mysql'"**
- Run: `pip install mysql-connector-python`

**Error: "Access denied for user 'root'@'localhost'"**
- Check your password in `MYSQL_CONFIG`
- Make sure MySQL is running

**Error: "Unknown database 'employee_db'"**
- Run the SQL commands from Step 2 to create the database

**Error: "Can't connect to MySQL server"**
- Make sure MySQL service is running on your machine
- Windows: Start MySQL from Services or Command Prompt
