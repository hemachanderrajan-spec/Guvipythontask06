from functools import total_ordering


class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def calculate_salary(self):
        return self.salary

    def display(self):
        print(f"Employee Name: {self.name}")
        print(f"Total Salary: {self.calculate_salary()}")

class RegularEmployee(Employee):
    def __init__(self,name,salary,bonus):
        super().__init__(name,salary)
        self.bonus= bonus

    def calculate_salary(self):
         total = self.salary + self.bonus
         return total

class ContractEmployee(Employee):
    def __init__(self,name,hourly_rate,hours_worked):
        super().__init__(name,salary=0)
        self.hourly_rate=hourly_rate
        self.hours_worked=hours_worked

    def calculate_salary(self):
        total = self.hourly_rate*self.hours_worked
        return total

class Manager(Employee):
    def __init__(self,name,salary,allowance,bonus):
        super().__init__(name,salary)
        self.allowance=allowance
        self.bonus=bonus

    def calculate_salary(self):
        total = self.salary + self.allowance + self.bonus
        return total



if __name__ == '__main__':
    e1 = RegularEmployee("vidhya",20000,10000)
    e2 = ContractEmployee("Pappu",700,25)
    e3 = Manager("Krish",25000,1000,10000)
    print(" Regular employee: ")
    e1.display()
    print("\n Contract Employee: ")
    e2.display()
    print("\n Manager: ")
    e3.display()
