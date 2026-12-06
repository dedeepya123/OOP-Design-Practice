class Employee:

    company_name = "Qualcomm"

    def __init__(self, name, salary):
        self.name = name
        self.validate_salary(salary)
        self.salary = salary

    @staticmethod
    def validate_salary(salary):
        if not isinstance(salary, int) or isinstance(salary, bool):
            raise TypeError("Salary must be a valid integer")

        if salary < 1000:
            raise ValueError("Salary must be at least 1000")

    @classmethod
    def change_company_name(cls, new_name):
        cls.company_name = new_name

    def increase_salary(self, amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("Increment must be an integer")

        if amount <= 0:
            raise ValueError("Increment must be greater than 0")

        self.salary += amount
```
