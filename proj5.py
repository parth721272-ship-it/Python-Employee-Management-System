# ------------------------------
# Base Class: Employee
# ------------------------------
class Employee:

    # Constructor (object create thata time call thay)
    def __init__(self, employee_id=None, name=None, age=None, salary=0):
        self.__employee_id = employee_id   # private variable __(direct access nai thai)
        self.name = name                   # public variable
        self.age = age
        self.__salary = salary             # private variable __(direct access nai thai)

    # Getter method (employee id melva mate)
    def get_employee_id(self):
        return self.__employee_id

    # Setter method (employee id set karva mate)
    def set_employee_id(self, emp_id):
        self.__employee_id = emp_id

    # Getter method (salary melva mate)
    def get_salary(self):
        return self.__salary

    # Setter method (salary update karva mate)
    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Salary positive hovi joie!")

    # Display method (employee details batave)
    def display(self):
        print(f"ID: {self.__employee_id}, Name: {self.name}, Age: {self.age}, Salary: {self.__salary}")

    # Destructor (object delete thata call thay)
    def __del__(self):
        print(f"{self.name} no object delete thai gayo")


# ------------------------------
# Derived Class: Manager
# ------------------------------
class Manager(Employee):

    # Constructor (parent thi values lai ne navi field add kare)
    def __init__(self, employee_id, name, age, salary, department):
        super().__init__(employee_id, name, age, salary)  # parent constructor call
        self.department = department  # extra attribute

    # Method overriding (display method change kari)
    def display(self):
        super().display()  # parent display call
        print(f"Department: {self.department}")  # extra info add


# ------------------------------
# Derived Class: Developer
# ------------------------------
class Developer(Employee):

    # Constructor
    def __init__(self, employee_id, name, age, salary, programming_language):
        super().__init__(employee_id, name, age, salary)
        self.programming_language = programming_language  # extra field

    # Method overriding
    def display(self):
        super().display()
        print(f"Programming Language: {self.programming_language}")


# ------------------------------
# Employee list (data store karva mate)
# ------------------------------
employees = []


# ------------------------------
# Add Employee Function
# ------------------------------
def add_employee():
    print("\n1. Manager\n2. Developer")
    choice = int(input("Choice enter karo: "))

    emp_id = input("ID enter karo: ")
    name = input("Name enter karo: ")
    age = int(input("Age enter karo: "))
    salary = float(input("Salary enter karo: "))

    # User choice pramane object create thay
    if choice == 1:
        dept = input("Department enter karo: ")
        emp = Manager(emp_id, name, age, salary, dept)

    elif choice == 2:
        lang = input("Programming language enter karo: ")
        emp = Developer(emp_id, name, age, salary, lang)

    else:
        print("Wrong choice!")
        return

    employees.append(emp)  # list ma add
    print("Employee successfully add thay gayo!")


# ------------------------------
# Display All Employees
# ------------------------------
def display_all():
    if not employees:
        print("Koi employee nathi!")
        return

    # Loop thi badha employees print thay
    for emp in employees:
        print("\n--- Employee Details ---")
        emp.display()


# ------------------------------
# Update Salary
# ------------------------------
def update_salary():
    emp_id = input("Employee ID enter karo: ")

    for emp in employees:
        if emp.get_employee_id() == emp_id:
            new_salary = float(input("Navi salary enter karo: "))
            emp.set_salary(new_salary)  # setter use kari
            print("Salary update thai gai!")
            return

    print("Employee malyo nathi!")


# ------------------------------
# Remove Employee
# ------------------------------
def remove_employee():
    emp_id = input("Delete karva mate ID enter karo: ")

    for emp in employees:
        if emp.get_employee_id() == emp_id:
            employees.remove(emp)  # list mathi remove
            print("Employee delete thai gayo!")
            return

    print("Employee malyo nathi!")


# ------------------------------
# Main Menu (UI)
# ------------------------------
def main():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Update Salary")
        print("4. Remove Employee")
        print("5. Check Subclass")
        print("6. Exit")

        choice = int(input("Choice enter karo: "))

        if choice == 1:
            add_employee()

        elif choice == 2:
            display_all()

        elif choice == 3:
            update_salary()

        elif choice == 4:
            remove_employee()

        elif choice == 5:
            # issubclass check kare che ke child class che ke nai
            print("Manager subclass che?", issubclass(Manager, Employee))
            print("Developer subclass che?", issubclass(Developer, Employee))

        elif choice == 6:
            print("Program bandh thai gayo!")
            break

        else:
            print("Invalid choice!")


# Program start
main()