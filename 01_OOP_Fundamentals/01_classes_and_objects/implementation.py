class BankAccount:

    def __init__(self, account_holder_name):
        self.account_holder_name = account_holder_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    def validate_amount(self, amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("Amount must be an integer")

        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

    def deposit(self, amount):
        self.validate_amount(amount)
        self.__balance += amount

    def withdraw(self, amount):
        self.validate_amount(amount)

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
