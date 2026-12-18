class Company:
    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position

        def get_details(self):
            return f"{self.name} {self.position}"

    def __init__(self, company_name):
        self.company_name = company_name
        self.employees = []

    def add_employee(self, name, position):
        new_employee = self.Employee(name, position)
        self.employees.append(new_employee)

    def employees_list(self):
        return [employee.get_details() for employee in self.employees]


company1 = Company("Krusty Krab")
company2 = Company("chum bucket")

company1.add_employee("Eugene", "manager")
company1.add_employee("sponge", "cook")
company1.add_employee("squid", "cashier")

company2.add_employee("jeffery", "cooking")
company2.add_employee("bob", "assistant")


print(company1.employees_list())
print(company2.employees_list())

for employee in company1.employees_list():
    print(employee)

for employee in company2.employees_list():
    print(employee)    


