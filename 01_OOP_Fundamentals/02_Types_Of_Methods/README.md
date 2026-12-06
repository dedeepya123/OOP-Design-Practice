# Exercise 2: Instance Methods, Class Methods and Static Methods

## 1. Objective

Understand the three types of methods in Python, when to use each one, and how to decide which method type is appropriate based on the responsibility of an operation.

We implemented an `Employee` class to practise these concepts.

---

## 2. Problem: Employee Management

Design an Employee class with the following requirements:

1. Every employee has a name and salary.
2. Every employee belongs to a common company.
3. The company name can be changed for all employees.
4. Salary must satisfy validation rules.
5. An employee's salary can be increased.

### Identifying the method types

Before implementing, identify what each operation depends on.

| Requirement | Method type | Reason |
|---|---|---|
| Increase salary of a particular employee | Instance method | Depends on an individual employee's salary |
| Change company name for all employees | Class method | Modifies shared class-level information |
| Validate salary | Static method | Validation does not depend on a particular employee or class state |

**Important reasoning:**

Choose a method type based on what the operation needs access to, not simply based on the method's name.

---

## 3. Instance Methods

### What are they?

Instance methods operate on an individual object.

- Receive `self` as the first argument automatically.
- Can access and modify instance attributes.
- Can also access class attributes through the instance or class.

Example:

```python
def increase_salary(self, amount):
    self.salary += amount
```

When we call:

```python
emp1.increase_salary(500)
```

Python automatically passes `emp1` as `self`.

Conceptually, this is equivalent to:

```python
Employee.increase_salary(emp1, 500)
```

### Important: Calling an instance method using the class name

An instance method can be called using the class name, but the object must be passed explicitly.

```python
emp1.increase_salary(500)

Employee.increase_salary(emp1, 500)
```

This will not work:

```python
Employee.increase_salary(500)
```

Because `500` is treated as the first argument (`self`), and the required `amount` argument is missing.

**Remember:** Instance methods need an object to operate on, whether it is supplied automatically through the object call or explicitly through the class call.

---

## 4. Class Methods

### What are they?

Class methods operate on the class rather than on an individual object.

- Declared using `@classmethod`.
- Receive `cls` as the first argument automatically.
- Can access and modify class attributes.
- Do not automatically receive an individual object.

Example:

```python
company_name = "Qualcomm"

@classmethod
def change_company_name(cls, new_name):
    cls.company_name = new_name
```

Calling:

```python
Employee.change_company_name("ABC")
```

Python automatically passes the `Employee` class as `cls`.

Conceptually:

```python
Employee.change_company_name(Employee, "ABC")
```

### Why use a class method?

Suppose we have:

```python
emp1 = Employee("Harry", 5000)
emp2 = Employee("Deepy", 6000)
```

Both employees belong to the same company.

Changing the class-level company name should be reflected when accessing the company name through either object, provided neither object has an overriding instance attribute.

### Important distinction

A class method cannot directly access instance attributes such as `self.salary`, because it does not receive an instance.

It can access class-level information through `cls`.

---

## 5. Static Methods

### What are they?

Static methods are utility methods logically associated with a class but independent of its instance and class state.

- Declared using `@staticmethod`.
- Do not receive `self` or `cls` automatically.
- Work using the arguments explicitly passed to them.

Example:

```python
@staticmethod
def validate_salary(salary):
    if not isinstance(salary, int) or isinstance(salary, bool):
        raise TypeError("Salary must be an integer")

    if salary < 1000:
        raise ValueError("Salary must be at least 1000")
```

### Why did we choose a static method for salary validation?

Our reasoning:

- Salary validation follows the same rules for every employee.
- It does not need to access an individual employee's name or salary.
- It does not need to access or modify class-level state.
- Therefore, it can be a static method.

**Important clarification:**

A static method is not automatically available to every object. It is defined on the class and can be called through the class or an instance.

---

## 6. Comparison: All Three Method Types

| Property | Instance method | Class method | Static method |
|---|---|---|---|
| Decorator | None | `@classmethod` | `@staticmethod` |
| First argument | `self` | `cls` | None |
| Receives object automatically | Yes, through object call | No | No |
| Receives class automatically | No | Yes | No |
| Access instance attributes | Yes | Not directly | Not directly |
| Access class attributes | Yes | Yes | Not directly |
| Main purpose | Object behaviour | Class-level behaviour | Utility operations |

### Conceptual calls

```python
emp1.increase_salary(500)

Employee.change_company_name("ABC")

Employee.validate_salary(5000)
```

Equivalent argument passing:

```python
Employee.increase_salary(emp1, 500)
Employee.change_company_name(Employee, "ABC")
Employee.validate_salary(5000)
```

---

## 7. Important Confusion: Where Should Validation Happen?

While implementing the Employee class, I was confused about whether salary should be assigned before or after validation.

### Incorrect approach

```python
def __init__(self, name, salary):
    self.name = name
    self.salary = salary
    self.validate_salary(salary)
```

Here, the salary is assigned before validation.

### Correct reasoning

We should validate input before assigning it to the object's state.

```python
def __init__(self, name, salary):
    self.name = name
    self.validate_salary(salary)
    self.salary = salary
```

### Why?

The constructor is responsible for initializing the object's state.

The validation method checks whether the supplied input satisfies the requirements.

Therefore:

1. Receive input.
2. Validate input.
3. Assign it to the object only if validation succeeds.

### What happens if validation fails during object initialization?

Consider:

```python
emp1 = Employee("Harry", 200)
```

Python performs two important steps:

1. `__new__` creates the object.
2. `__init__` initializes the object.

If `__init__` raises an exception:

- Initialization fails.
- The constructor call does not return successfully.
- The assignment to `emp1` does not happen.
- We cannot use `emp1` as a successfully constructed object.

**Important:** We do not need to manually prevent object creation inside `__init__`. Raising an exception when validation fails is sufficient.

### Do we need try/except inside the constructor?

Usually, no.

```python
def __init__(self, name, salary):
    self.validate_salary(salary)
    self.salary = salary
```

If validation raises an exception, it propagates to the caller.

The caller can handle it:

```python
try:
    emp1 = Employee("Harry", 200)
except ValueError as error:
    print(error)
```

**Remember:** Use `try/except` where you want to handle an exception. Do not catch an exception just to hide it or continue with invalid state.

---

## 8. Another Important Design Decision: Validating Salary Increments

Initially, I used the same salary validation method inside `increase_salary()`.

However, this raised an important question.

Suppose:

- Current salary = 5000
- Requested increment = 500
- Minimum initial salary = 1000

Should the increment of 500 be rejected?

No. The increment and the final salary represent different things.

### Correct reasoning

- Initial salary must be at least 1000.
- Increment must be a positive integer.
- Resulting salary must continue to satisfy the salary rules.

For example:

```python
emp1 = Employee("Harry", 5000)
emp1.increase_salary(500)
```

Expected salary: 5500.

If an invalid increment is provided, the existing salary must remain unchanged.

**Remember:** Validate the actual business requirement. Do not blindly reuse a validation rule for a different kind of input.

---

## 10. Things to Remember

1. Instance methods operate on individual object state.
2. Class methods operate on class-level state.
3. Static methods are independent utility operations associated with a class.
4. `self` represents the current object.
5. `cls` represents the class.
6. Python automatically passes `self` and `cls` in their respective method calls.
7. Instance methods can be called using the class name if the instance is explicitly passed.
8. Validate inputs before modifying object state.
9. An exception during `__init__` prevents the constructor call from returning successfully.
10. Use `try/except` at the appropriate caller level when an exception needs to be handled.

---

## 11. Interview Questions to Practise

1. What is the difference between instance, class and static methods?
2. When would you use a class method instead of an instance method?
3. Can we call an instance method using the class name?
4. Can a class method access instance variables?
5. Can a static method access class attributes?
6. Why did we use a static method for salary validation?
7. What is the difference between `self` and `cls`?
8. What happens if an exception is raised inside `__init__`?
9. What is the difference between `__new__` and `__init__`?
10. When should validation happen during object initialization?

## 12. My Learning Reflection

The main lesson from this exercise:

Do not choose a method type based on syntax alone. First ask:

- Does this operation depend on an individual object's state?
- Does it operate on shared class-level state?
- Does it need neither and simply perform a utility operation?

That reasoning determines whether an instance method, class method or static method is appropriate.
