# Employee Management System

## Project Overview
Employee Management System ek Python based console application che je Object Oriented Programming (OOP) concepts use kari employee details manage kare che.

Aa project ma user:
- Employee add kari shake che
- Employee display kari shake che
- Salary update kari shake che
- Employee delete kari shake che
- Subclass relationship check kari shake che

---

# Features

## 1. Add Employee
User Manager athva Developer add kari shake che.

## 2. Display Employees
Badha employees ni details display thay che.

## 3. Update Salary
Employee ni salary update kari shake che.

## 4. Remove Employee
Employee record delete kari shake che.

## 5. Check Subclass
`issubclass()` function thi inheritance check thay che.

---

# OOP Concepts Used

| Concept | Description |
|---|---|
| Class | Employee, Manager, Developer |
| Object | Employee objects |
| Constructor | `__init__()` |
| Destructor | `__del__()` |
| Inheritance | Manager & Developer inherit Employee |
| Encapsulation | Private variables (`__salary`) |
| Getter/Setter | Data access control |
| Method Overriding | `display()` method |
| Polymorphism | Same method different behavior |

---

# Classes Used

## 1. Employee (Base Class)

### Attributes
- Employee ID
- Name
- Age
- Salary

### Methods
- `get_employee_id()`
- `set_employee_id()`
- `get_salary()`
- `set_salary()`
- `display()`

---

## 2. Manager (Derived Class)

### Extra Attribute
- Department

### Extra Functionality
- Department display kare che

---

## 3. Developer (Derived Class)

### Extra Attribute
- Programming Language

### Extra Functionality
- Programming language display kare che

---

# Functions Used

| Function | Purpose |
|---|---|
| `add_employee()` | Employee add kare |
| `display_all()` | Badha employees display kare |
| `update_salary()` | Salary update kare |
| `remove_employee()` | Employee delete kare |
| `main()` | Main menu handle kare |

---

# Technologies Used
- Python 3
- OOP Concepts
- Lists
- Loops
- Conditional Statements

---

# How to Run

## Step 1
Python install karo.

## Step 2
File save karo:
```bash
employee_management.py
