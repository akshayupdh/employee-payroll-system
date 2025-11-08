class Employee:
    def __init__(self, emp_id, name, emp_type):
        self.emp_id = emp_id
        self.name = name
        self.emp_type = emp_type
        self.salary = 0

    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, basic, hra, da):
        super().__init__(emp_id, name, "Full Time Employee")
        self.basic = basic
        self.hra = hra
        self.da = da

    def calculate_salary(self):
        self.salary = self.basic + self.hra + self.da
        return self.salary


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hours, rate):
        super().__init__(emp_id, name, "Part Time Employee")
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        self.salary = self.hours * self.rate
        return self.salary


# Main Program
employees = []

while True:
    print("\nOptions: add_full, add_part, list, salary, exit")
    choice = input("Enter option: ").lower()

    if choice == "add_full":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        basic = float(input("Enter Basic Pay: "))
        hra = float(input("Enter HRA: "))
        da = float(input("Enter DA: "))
        emp = FullTimeEmployee(emp_id, name, basic, hra, da)
        employees.append(emp)
        print("Full-time employee added successfully!")

    elif choice == "add_part":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        hours = float(input("Enter Hours Worked: "))
        rate = float(input("Enter Rate per Hour: "))
        emp = PartTimeEmployee(emp_id, name, hours, rate)
        employees.append(emp)
        print("Part-time employee added successfully!")

    elif choice == "list":
        print("\nEmployee List:")
        for emp in employees:
            print(f"{emp.emp_id} {emp.name} - {emp.emp_type}")

    elif choice == "salary":
        print("\nEmployee Salaries:")
        for emp in employees:
            print(f"{emp.emp_id} {emp.name} Net Salary: {emp.calculate_salary()}")

    elif choice == "exit":
        print("Exiting program...")
        break

    else:
        print("Invalid option! Try again.")