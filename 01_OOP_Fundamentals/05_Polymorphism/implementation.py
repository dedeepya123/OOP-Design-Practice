
# Lesson 5: Polymorphism

# -----------------------------------------
# Example 1: Polymorphism through inheritance
# -----------------------------------------

from abc import ABC, abstractmethod


class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTime(Employee):

    def __init__(self, monthly_salary):
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary * 12


class Contract(Employee):

    def __init__(self, hourly_rate, hours_worked):
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):

    def __init__(self, monthly_stipend, months_worked):
        self.monthly_stipend = monthly_stipend
        self.months_worked = months_worked

    def calculate_salary(self):
        return self.monthly_stipend * self.months_worked


def demonstrate_inheritance_polymorphism():

    employees = [
        FullTime(5000),
        Contract(50, 160),
        Intern(1000, 3)
    ]

    for employee in employees:
        print(
            type(employee).__name__,
            employee.calculate_salary()
        )


# -----------------------------------------
# Example 2: Polymorphism through duck typing
# -----------------------------------------

class PDFExporter:

    def export(self):
        print("Exporting PDF")


class CSVExporter:

    def export(self):
        print("Exporting CSV")


def generate_report(exporter):
    """
    This function expects an object that provides
    an export() method.

    It does not require a particular parent class.
    """
    exporter.export()


def demonstrate_duck_typing():

    pdf = PDFExporter()
    csv = CSVExporter()

    generate_report(pdf)
    generate_report(csv)


# -----------------------------------------
# Main
# -----------------------------------------

if __name__ == "__main__":

    print("Inheritance-based polymorphism:")
    demonstrate_inheritance_polymorphism()

    print("\nDuck typing:")
    demonstrate_duck_typing()
