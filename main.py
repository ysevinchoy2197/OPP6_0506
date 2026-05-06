class Teacher:
    def __init__(self, name, subject, salary):
        self.name = name
        self._subject = subject
        self.__salary = salary

    def teach(self, hours):
        print(f"Teaching {hours} hours")

    def increase_salary(self, x):
        self.__salary += x

    def info(self):
        print(f"Salary:{self.__salary}")
