# Exercise 1: BankAccount – Classes, Objects and Encapsulation

## 1. Problem

Implement a BankAccount class that supports:

- Creating a bank account with an account holder's name.
- Depositing money.
- Withdrawing money.
- Reading the current balance.

### Requirements

1. Every account starts with a balance of 0.
2. Deposit amount must be a positive integer.
3. Withdrawal amount must be a positive integer.
4. Withdrawal must not exceed the available balance.
5. Internal balance must not be directly modifiable from outside the class.

## 2. OOP Concepts Practised

### Classes and Objects

- `BankAccount` is the class (blueprint).
- `account1` and `account2` are separate objects.
- Each object maintains its own state.
- Each object has its own account holder name and balance.

### Encapsulation

Encapsulation combines data and the methods that operate on that data while controlling access to the internal state.

**Problem without encapsulation:**

If balance were public, external code could directly modify it:

```python
account.balance = -500
```

This could violate the bank account's business rules.

**Our approach:**

- Store balance using `__balance`.
- Modify it only through `deposit()` and `withdraw()`.
- Validate operations before changing the balance.

Note: Python's double underscore triggers name mangling. It discourages direct access but does not enforce absolute privacy.

### Properties (`@property`)

A property allows a method to be accessed like an attribute.

```python
@property
def balance(self):
    return self.__balance
```

This provides read-only access:

```python
print(account.balance)
```

Without a property setter, assigning to `account.balance` raises `AttributeError`.

**Why use it?**

We want external code to read the balance without directly exposing the internal variable or allowing uncontrolled modification.

### Validation and Reusability

Both deposit and withdrawal require amount validation.

Instead of duplicating the checks, we extracted them into:

```python
def validate_amount(self, amount):
    ...
```

This keeps the validation logic reusable.

## 3. Important Design Decisions

1. Keep balance private because it represents internal object state.
2. Expose balance through a read-only property.
3. Validate input before modifying the balance.
4. Keep failed operations from changing object state.
5. Keep simple validation within BankAccount rather than introducing an unnecessary separate Validator class.

## 4. Exception Handling

Raising an exception immediately stops execution of the current method.

The caller can handle the exception using `try/except` if it needs to continue executing subsequent operations.

## 5. Key Takeaways

- A class defines behaviour and structure; objects maintain independent state.
- Encapsulation protects object invariants.
- `@property` provides controlled attribute-style access.
- Validation should happen before state mutation.
- Extract repeated logic into reusable methods when appropriate.

## 6. Interview Questions

1. What is the difference between a class and an object?
2. What is encapsulation? Why do we need it?
3. Is `__balance` truly private in Python?
4. What is name mangling?
5. What does `@property` do?
6. What is the difference between a property and a getter method?
7. Why should validation happen before modifying object state?
8. When would you extract validation into a separate class?
