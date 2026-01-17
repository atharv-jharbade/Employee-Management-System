import sqlite3


class EmployeeManagementSystem:
    def __init__(self):
        self.conn = sqlite3.connect("employees.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            emp_id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT,
            salary REAL
        )
        """)
        self.conn.commit()

    def add_employee(self):
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        self.cursor.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?)",
            (emp_id, name, department, salary)
        )
        self.conn.commit()
        print("✅ Employee added successfully")

    def view_employees(self):
        self.cursor.execute("SELECT * FROM employees")
        records = self.cursor.fetchall()

        if not records:
            print("No employees found")
            return

        print("\n--- Employee List ---")
        for emp in records:
            print(f"ID: {emp[0]} | Name: {emp[1]} | Dept: {emp[2]} | Salary: ₹{emp[3]}")

    def update_salary(self):
        emp_id = int(input("Enter Employee ID: "))
        new_salary = float(input("Enter New Salary: "))

        self.cursor.execute(
            "UPDATE employees SET salary=? WHERE emp_id=?",
            (new_salary, emp_id)
        )
        self.conn.commit()
        print("✅ Salary updated")

    def delete_employee(self):
        emp_id = int(input("Enter Employee ID to delete: "))

        self.cursor.execute(
            "DELETE FROM employees WHERE emp_id=?",
            (emp_id,)
        )
        self.conn.commit()
        print("❌ Employee deleted")

    def menu(self):
        while True:
            print("\n--- EMPLOYEE MANAGEMENT SYSTEM ---")
            print("1. Add Employee")
            print("2. View Employees")
            print("3. Update Salary")
            print("4. Delete Employee")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.view_employees()
            elif choice == "3":
                self.update_salary()
            elif choice == "4":
                self.delete_employee()
            elif choice == "5":
                print("Exiting system...")
                break
            else:
                print("Invalid choice")


if __name__ == "__main__":
    system = EmployeeManagementSystem()
    system.menu()
