class Employee:
    def __init__(self, name, age, job, salary):
        self.name = name
        self.age = age
        self.job = job
        self.salary = salary

    def profile(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Job:", self.job)
        print("Salary:", self.salary)
employee = Employee("John", 30, "Engineer", 3000)
employee.profile()

