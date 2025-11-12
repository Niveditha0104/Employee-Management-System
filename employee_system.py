import mysql.connector

# Function to connect to the database
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="@bunny1099",  
        database="EmployeeDB"
    )

# Function to add an employee
def add_employee(name, department, position, salary):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO Employee (name, department, position, salary) VALUES (%s, %s, %s, %s)"
    values = (name, department, position, salary)
    cursor.execute(sql, values)
    conn.commit()
    print(f"Employee '{name}' added successfully with ID {cursor.lastrowid}")
    cursor.close()
    conn.close()

# Function to view all employees
def view_employees():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Employee")
    rows = cursor.fetchall()
    print("\nEmployee List:")
    print("ID | Name | Department | Position | Salary")
    print("--------------------------------------------")
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
    cursor.close()
    conn.close()

# Function to update an employee
def update_employee(emp_id, name=None, department=None, position=None, salary=None):
    conn = get_connection()
    cursor = conn.cursor()
    updates = []
    values = []

    if name:
        updates.append("name=%s")
        values.append(name)
    if department:
        updates.append("department=%s")
        values.append(department)
    if position:
        updates.append("position=%s")
        values.append(position)
    if salary is not None:
        updates.append("salary=%s")
        values.append(salary)

    if not updates:
        print("No updates provided.")
        return

    values.append(emp_id)
    sql = f"UPDATE Employee SET {', '.join(updates)} WHERE emp_id=%s"
    cursor.execute(sql, values)
    conn.commit()
    print(f"Employee ID {emp_id} updated successfully.")
    cursor.close()
    conn.close()

# Function to delete an employee
def delete_employee(emp_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Employee WHERE emp_id=%s", (emp_id,))
    conn.commit()
    print(f"Employee ID {emp_id} deleted successfully.")
    cursor.close()
    conn.close()

# Menu for user interaction
def menu():
    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Employee Stats")
        print("7. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            name = input("Name: ")
            department = input("Department: ")
            position = input("Position: ")
            salary = float(input("Salary: "))
            add_employee(name, department, position, salary)

        elif choice == '2':
            view_employees()

        elif choice == '3':
            emp_id = int(input("Enter Employee ID to update: "))
            name = input("New Name (leave blank to skip): ")
            department = input("New Department (leave blank to skip): ")
            position = input("New Position (leave blank to skip): ")
            salary_input = input("New Salary (leave blank to skip): ")
            salary = float(salary_input) if salary_input else None
            update_employee(emp_id, name or None, department or None, position or None, salary)

        elif choice == '4':
            emp_id = int(input("Enter Employee ID to delete: "))
            delete_employee(emp_id)
        elif choice == '5':
            search_employee()
        elif choice == '6':
            employee_stats()
        elif choice == '7':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
def search_employee():
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\nSearch by: 1. Name  2. Department")
    choice = input("Enter choice (1 or 2): ")
    
    keyword = input("Enter search keyword: ")
    
    if choice == '1':
        sql = "SELECT * FROM Employee WHERE name LIKE %s"
    elif choice == '2':
        sql = "SELECT * FROM Employee WHERE department LIKE %s"
    else:
        print("Invalid choice")
        return
    
    values = (f"%{keyword}%",)
    cursor.execute(sql, values)
    rows = cursor.fetchall()
    
    if rows:
        print("\nSearch Results:")
        print("ID | Name | Department | Position | Salary")
        print("--------------------------------------------")
        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
    else:
        print("No employees found.")
    
    cursor.close()
    conn.close()
def employee_stats():
    # Connect to MySQL database
    conn = get_connection()
    cursor = conn.cursor()
    
    # SQL query to get total employees and average salary
    cursor.execute("SELECT COUNT(*) AS total, AVG(salary) AS avg_salary FROM Employee")
    total, avg_salary = cursor.fetchone()
    
    # Display results
    print("\nEmployee Statistics:")
    print(f"Total Employees: {total}")
    print(f"Average Salary: {avg_salary:.2f}")
    
    # Close connection
    cursor.close()
    conn.close()

# Run the menu
if __name__ == "__main__":
    menu()
