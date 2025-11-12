**Employee Management System**
A Python project uses MySQL to create an employee record management system which enables users to Add, View, Update, Delete, Search for employees, and view Stats. 

**Features**
- The system enables users to add new employees while showing all existing employees and allowing updates and deletions of employee records. 
- The system lets users find employees by entering their names or choosing from available departments. 
- The system provides two main statistics, which include the total number of employees and the average salary amount. 

**Setup**
1. Install Python
2. Install MySQL Connector: pip install mysql-connector-python
3. Create database

**sql**
CREATE DATABASE EmployeeDB;
USE EmployeeDB;
CREATE TABLE Employee (
    emp_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(50),
    position VARCHAR(50),
    salary DECIMAL(10,2)
);
*Update db_connect.py with your MYSQL credentials

**Run**
python employee_system.py

**output**

--- Employee Management System ---
1. Add Employee
2. View Employees
3. Update Employee
4. Delete Employee
5. Search Employee
6. Employee Stats
7. Exit
Enter your choice (1-7):
