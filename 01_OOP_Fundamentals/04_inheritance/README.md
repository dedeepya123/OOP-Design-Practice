
# Lesson 4 — Inheritance: Employee Management System

## 1. Objective

Understand how to use inheritance to model different types of employees that share common attributes and behavior but have their own salary calculation logic.

We have three employee types:

1. **FullTime**
   - Has a fixed monthly salary.
   - Annual salary = monthly salary × 12.

2. **Contract**
   - Has an hourly rate and number of hours worked.
   - Salary = hourly rate × hours worked.

3. **Intern**
   - Has a monthly stipend and number of months worked.
   - Salary = monthly stipend × months worked.

Our goal is to design these classes without duplicating common code.

---

## 2. Start with the requirements

Before writing classes, identify what is common and what is different.

### Common attributes

Every employee has:
- employee_name
- employee_id
- employee_department

### Common behavior

Every employee should support:

```python
calculate_salary()
```

### Specialized attributes and behavior

| Employee type | Specialized attributes | Calculation |
|---|---|---|
| FullTime | monthly_salary | monthly_salary × 12 |
| Contract | hourly_rate, hours_worked | hourly_rate × hours_worked |
| Intern | monthly_stipend, months_worked | monthly_stipend × months_worked |

This tells us that we need a common parent class and specialized child classes.

---

## 3. Why inheritance?

First, ask:

**Is a FullTime employee an Employee?**

Yes.

**Is a Contract employee an Employee?**

Yes.

**Is an Intern an Employee?**

Yes.

These are all IS-A relationships. Therefore, inheritance is appropriate.

### IS-A vs HAS-A

- IS-A relationship → Inheritance.
- HAS-A relationship → Composition.

For example:

- FullTime IS-A Employee.
- Contract IS-A Employee.
- Employee HAS-A Department.

We should not inherit `Employee` from `Department`, because an employee is not a department.

**Important:** Do not use inheritance merely because two classes share some attributes. The relationship itself must make sense.

---

## 4. Design the parent class — Employee

The parent class contains:

1. Common attributes.
2. A common interface for salary calculation.
3. Shared validation logic.

We make `Employee` an abstract class because every employee type must implement its own salary calculation.

```python
from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, employee_name, employee_id, employee_department):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.employee_department = employee_department

    @abstractmethod
    def calculate_salary(self):
        raise NotImplementedError
```

### Why an abstract class?

- We want all employee types to support `calculate_salary()`.
- However, the parent class does not know the correct salary formula.
- Each child class must provide its own implementation.
- We should not create a generic Employee object without a meaningful salary calculation.

An abstract class cannot be instantiated while it has unimplemented abstract methods.

**Remember:** An abstract class can still have constructors, instance attributes, and normal concrete methods. Not every method needs to be abstract.

---

## 5. Initialize common attributes using super()

Each child class has its own constructor because it receives specialized attributes.

For example:

```python
class FullTime(Employee):

    def __init__(self, employee_name, employee_id,
                 employee_department, monthly_salary):

        super().__init__(
            employee_name,
            employee_id,
            employee_department
        )

        self.monthly_salary = monthly_salary
```

### What does super() do?

`super().__init__(...)` calls the parent class constructor.

This means:

- Parent initializes common attributes.
- Child initializes its specialized attributes.

Without `super()`, we would have to repeat the common initialization in every child class.

**Important:** If a child defines its own `__init__`, Python does not automatically call the parent constructor. We explicitly call `super().__init__()` when parent initialization is needed.

---

## 6. Method overriding

Every employee type has a different salary calculation.

However, the operation should have the same method name:

```python
def calculate_salary(self):
```

Each child overrides the parent method with its own implementation.

### FullTime

```python
def calculate_salary(self):
    return self.monthly_salary * 12
```

### Contract

```python
def calculate_salary(self):
    return self.hourly_rate * self.hours_worked
```

### Intern

```python
def calculate_salary(self):
    return self.monthly_stipend * self.months_worked
```

This is called **method overriding**.

The child provides its own implementation of a method defined by the parent.

### Why keep the same method signature?

All employee objects should expose the same interface.

Since the required salary information is already stored in each object, we don't need to pass hours or months again when calling `calculate_salary()`.

The method can use the object's state through `self`.

---

## 7. Polymorphism

Polymorphism allows different object types to be used through the same interface.

Consider:

```python
employees = [
    FullTime(...),
    Contract(...),
    Intern(...)
]

for employee in employees:
    print(employee.calculate_salary())
```

We call exactly the same method on every object.

But Python executes the implementation belonging to the actual object type.

- FullTime executes its salary calculation.
- Contract executes its salary calculation.
- Intern executes its salary calculation.

The caller does not need to know which concrete employee type it is dealing with.

We do not need to write:

```python
if isinstance(employee, FullTime):
    ...
elif isinstance(employee, Contract):
    ...
elif isinstance(employee, Intern):
    ...
```

**Why is this useful?**

Suppose we introduce a `PartTime` employee later.

As long as it implements `calculate_salary()`, we can add it to the same list. The loop does not need to change.

This is polymorphism through a common interface.

---

## 8. Shared validation using a static method

All employee types need to validate their specialized numeric values.

For example:
- Monthly salary must be positive.
- Hourly rate must be positive.
- Hours worked must be positive.
- Stipend must be positive.
- Months worked must be positive.

Instead of duplicating validation in every child class, we define one reusable method in `Employee`.

```python
@staticmethod
def validate_positive_value(field_name, value):

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field_name} must be an integer or float")

    if value <= 0:
        raise ValueError(f"{field_name} must be greater than zero")
```

### Why static method?

Ask:

- Does validation need an individual employee's state (`self`)? No.
- Does it need class-level state (`cls`)? No.
- Does it only need the arguments passed to it? Yes.

Therefore, a static method is appropriate.

### How to call it?

```python
Employee.validate_positive_value("Monthly salary", monthly_salary)
```

A common mistake is calling:

```python
validate_positive_value(...)
```

directly inside a child class. Python will not automatically find this inherited static method by its bare name.

Use the class name explicitly.

### Why validate in the constructor?

We want to prevent an employee object from being successfully created with invalid salary-related data.

Validate first, then assign the value to the object.

### TypeError vs ValueError

- `TypeError`: The input has an unsupported type.
- `ValueError`: The type is acceptable, but the value is invalid.

**Python detail:** `bool` is a subclass of `int`. Therefore, `isinstance(True, int)` returns `True`.

We explicitly reject booleans so that `True` cannot accidentally be accepted as a salary or number of hours.

---

## 9. Mistakes and confusions to remember

| Confusion / mistake | Correct understanding |
|---|---|
| Inheriting because classes are related | Inheritance should represent an IS-A relationship |
| Employee and Department | Employee HAS-A Department; this is composition |
| Repeating common attributes in every child | Initialize them in the parent and call `super()` |
| Putting all salary formulas in the parent | Each child has its own formula, so override the method |
| Different method names in child classes | Keep the common interface consistent |
| Passing hours/months to calculate_salary() again | Store them in the constructor and use `self` |
| Calling an inherited static method by its bare name | Use `Employee.validate_positive_value(...)` |
| Thinking static methods receive self | Static methods receive no implicit `self` or `cls` |
| Checking only whether value > 0 | Validate the type as well |
| Forgetting that bool is a subclass of int | Explicitly reject bool when only numeric quantities are allowed |
| Forgetting the parent constructor | Use `super().__init__(...)` |
| Typing the abstract method name differently | The child must implement the required abstract method name |

---

## 10. How to reason through inheritance problems

Use this sequence when approaching a new design problem.

1. **Identify the entities.** What are the objects in the problem?
2. **Identify common attributes.** What does every entity share?
3. **Identify common behavior.** What operations should every entity support?
4. **Check the relationship.** Is each specialized entity genuinely an IS-A version of the parent?
5. **Identify varying behavior.** Which methods need different implementations?
6. **Decide on abstraction.** Should the parent enforce implementation of certain methods?
7. **Initialize common state once.** Use the parent constructor and `super()`.
8. **Override varying behavior.** Keep method names and interfaces consistent.
9. **Validate inputs.** Ensure invalid data is rejected before being stored.
10. **Test polymorphism.** Put different child objects in one collection and call the common method.

Do not begin by writing inheritance syntax. First understand the relationships and responsibilities.

---

## 11. Interview questions to revisit

1. What is inheritance?
2. When should we use inheritance?
3. What is the difference between IS-A and HAS-A?
4. What is composition?
5. What does `super()` do?
6. What is method overriding?
7. What is an abstract class?
8. Can an abstract class have a constructor and concrete methods?
9. What happens if a child does not implement an abstract method?
10. What is polymorphism?
11. How is polymorphism demonstrated in this example?
12. What is the difference between static, class, and instance methods?
13. Why did we use a static method for validation?
14. Why should we validate inputs in the constructor?

---

## Key Takeaways

- **Inheritance** represents an IS-A relationship and allows specialized classes to reuse common state and behavior.
- **Abstraction** defines the interface that child classes must implement.
- **Method overriding** lets child classes provide their own implementation.
- **Polymorphism** lets the caller use different object types through the same interface.
- **super()** reuses parent initialization.
- **Static methods** are useful for shared operations that do not need instance or class state.

The important design question is:

**What is common, what varies, and what relationship exists between these classes?**

Once we answer these questions, the class structure becomes much easier to design.
