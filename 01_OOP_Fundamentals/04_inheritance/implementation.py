
from abc import ABC, abstractmethod


# --------------------------------------------------
# Parent class
# --------------------------------------------------

class Employee(ABC):

    def __init__(self, employee_name, employee_id, employee_department):

        # Common attributes shared by all employee types
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.employee_department = employee_department

    @abstractmethod
    def calculate_salary(self):
        """
        Every employee type must implement its own
        salary calculation.
        """
        raise NotImplementedError

    @staticmethod
    def validate_positive_value(field_name, value):
        """
        Shared validation logic.

        This method does not need instance state or
        class state, so a static method is appropriate.
        """

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(
                f"{field_name} must be an integer or float"
            )

        if value <= 0:
            raise ValueError(
                f"{field_name} must be greater than zero"
            )


# --------------------------------------------------
# Child class 1: FullTime
# --------------------------------------------------

class FullTime(Employee):

    def __init__(
        self,
        employee_name,
        employee_id,
        employee_department,
        monthly_salary
    ):

        # Initialize common employee attributes
        super().__init__(
            employee_name,
            employee_id,
            employee_department
        )

        # Validate specialized attribute
        Employee.validate_positive_value(
            "Monthly salary",
            monthly_salary
        )

        self.monthly_salary = monthly_salary

    # Override parent method
    def calculate_salary(self):
        return self.monthly_salary * 12


# --------------------------------------------------
# Child class 2: Contract
# --------------------------------------------------

class Contract(Employee):

    def __init__(
        self,
        employee_name,
        employee_id,
        employee_department,
        hourly_rate,
        hours_worked
    ):

        super().__init__(
            employee_name,
            employee_id,
            employee_department
        )

        Employee.validate_positive_value(
            "Hourly rate",
            hourly_rate
        )

        Employee.validate_positive_value(
            "Hours worked",
            hours_worked
        )

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


# --------------------------------------------------
# Child class 3: Intern
# --------------------------------------------------

class Intern(Employee):

    def __init__(
        self,
        employee_name,
        employee_id,
        employee_department,
        monthly_stipend,
        months_worked
    ):

        super().__init__(
            employee_name,
            employee_id,
            employee_department
        )

        Employee.validate_positive_value(
            "Monthly stipend",
            monthly_stipend
        )

        Employee.validate_positive_value(
            "Months worked",
            months_worked
        )

        self.monthly_stipend = monthly_stipend
        self.months_worked = months_worked

    def calculate_salary(self):
        return self.monthly_stipend * self.months_worked


# --------------------------------------------------
# Demonstrating polymorphism
# --------------------------------------------------

if __name__ == "__main__":

    employees = [

        FullTime(
            "Asha",
            101,
            "Engineering",
            monthly_salary=5000
        ),

        Contract(
            "Ravi",
            102,
            "Platform",
            hourly_rate=50,
            hours_worked=160
        ),

        Intern(
            "Maya",
            103,
            "AI",
            monthly_stipend=1000,
            months_worked=3
        )
    ]

    # Same method call, different implementations
    for employee in employees:

        print(
            employee.employee_name,
            type(employee).__name__,
            employee.calculate_salary()
        )
