class Employee:
    def __init__(self):
        self.__salary = 50000  
    def increment(self):
        self.__salary += 10000
    def deduct(self):
        self.__salary -= 5000
    def get_salary(self):
        print("Salary:", self.__salary)
emp=Employee()        
emp.increment()
emp.deduct()
emp.get_salary()

