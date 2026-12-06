
# Lesson 5 — Polymorphism

## 1. Objective

Understand polymorphism and how different objects can be used through a common interface while providing their own behavior.

**Polymorphism = One common interface, multiple implementations.**

The same method call can produce different behavior depending on the object receiving it.

---

## 2. Example: Employee Management System

We have three employee types:

- FullTime
- Contract
- Intern

All three support the same operation:

```python
calculate_salary()
```

However, each employee type calculates its salary differently.

| Employee type | Salary calculation |
|---|---|
| FullTime | monthly_salary × 12 |
| Contract | hourly_rate × hours_worked |
| Intern | monthly_stipend × months_worked |

Each child class overrides the `calculate_salary()` method defined in the abstract parent class.

### Implementation

```python
employees = [
    FullTime("Asha", 101, "Engineering", 5000),
    Contract("Ravi", 102, "Platform", 50, 160),
    Intern("Maya", 103, "AI", 1000, 3)
]

for employee in employees:
    print(employee.calculate_salary())
```

### What happens?

1. We iterate over different employee objects.
2. We call the same method on every object.
3. Python executes the implementation corresponding to the actual object's type.

The calling code does not need to know whether the object is FullTime, Contract, or Intern.

---

## 3. Concepts that work together

In our Employee example, three OOP concepts work together.

### A. Inheritance

All employee types inherit from the common parent class `Employee`.

```python
class FullTime(Employee):
    pass
```

### B. Method overriding

Each child class provides its own implementation of the parent's method.

```python
class FullTime(Employee):

    def calculate_salary(self):
        return self.monthly_salary * 12
```

### C. Polymorphism

We call the same method through the common interface.

```python
for employee in employees:
    employee.calculate_salary()
```

The actual implementation depends on the object.

**Remember:**

- Inheritance establishes the relationship between classes.
- Overriding provides specialized behavior.
- Polymorphism lets us use different objects through a common interface.

---

## 4. Why is polymorphism useful?

Imagine adding a new employee type called `PartTime`.

We implement its own `calculate_salary()` method.

We don't need to modify the existing processing loop.

```python
for employee in employees:
    print(employee.calculate_salary())
```

This makes the calling code extensible.

The caller depends on the common interface rather than individual implementations.

It also avoids unnecessary conditional logic.

Without polymorphism, we might write:

```python
if isinstance(employee, FullTime):
    ...
elif isinstance(employee, Contract):
    ...
elif isinstance(employee, Intern):
    ...
```

With polymorphism, each object handles its own behavior.

---

## 5. Polymorphism without inheritance — Duck Typing

Polymorphism in Python is not restricted to inheritance.

Python also supports duck typing.

**Duck typing:** An object is suitable for an operation if it provides the required behavior, regardless of its class or inheritance hierarchy.

Example:

```python
class PDFExporter:

    def export(self):
        print("Exporting PDF")


class CSVExporter:

    def export(self):
        print("Exporting CSV")


def generate_report(exporter):
    exporter.export()


pdf = PDFExporter()
csv = CSVExporter()

generate_report(pdf)
generate_report(csv)
```

### Why does this work?

`generate_report()` expects an object that supports `export()`.

It does not care whether the object inherits from a particular parent class.

Both objects provide the required method.

This is polymorphism through duck typing.

---

## 6. Inheritance-based polymorphism vs Duck typing

| Inheritance-based polymorphism | Duck typing |
|---|---|
| Common parent/interface is used | No common parent is required |
| Child classes override methods | Objects provide the expected methods |
| Relationship is explicitly represented | Compatibility is based on behavior |
| Example: Employee subclasses | Example: PDFExporter and CSVExporter |

Both approaches allow different objects to be used through a common operation.

---

## 7. Important takeaways

1. Polymorphism means one common interface with different implementations.
2. Method overriding is one way to achieve polymorphism.
3. Inheritance-based polymorphism uses a common parent class.
4. Python also supports polymorphism through duck typing.
5. Polymorphism reduces conditional logic.
6. It improves extensibility because new implementations can be added without changing the calling code.

**Most important design principle:**

The caller should depend on what an object can do, rather than needing to know exactly what type of object it is.

---

## 8. Interview questions

1. What is polymorphism?
2. How did we implement polymorphism in the Employee example?
3. What is the relationship between method overriding and polymorphism?
4. Can polymorphism exist without inheritance in Python?
5. What is duck typing?
6. How does polymorphism reduce conditional logic?
7. How does polymorphism improve extensibility?
8. What is the difference between inheritance-based polymorphism and duck typing?

---

## Quick revision

**Polymorphism = Same interface, different behavior.**

Example:

```python
for employee in employees:
    employee.calculate_salary()
```

The same method call executes different implementations depending on the actual object.
