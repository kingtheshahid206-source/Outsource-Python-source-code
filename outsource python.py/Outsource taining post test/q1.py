class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print(f"New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print(f"New balance: {self.__balance}")

    def get_balance(self):
        print(f"Current balance: {self.__balance}")
a1 = BankAccount()
a2 = BankAccount()

a1.deposit(5000)
a1.withdraw(2000)
a1.get_balance()

a2.deposit(3000)
a2.withdraw(1500)
a2.get_balance()
