import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="@bunny1099",
        database="EmployeeDB"
    )
    if conn.is_connected():
        print("Connected to MySQL database successfully!")
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if conn.is_connected():
        conn.close()
