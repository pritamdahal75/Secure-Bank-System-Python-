from abc import ABC, abstractmethod

# --------- Abstraction ----------
class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def getBalance(self):
        pass


# --------- Inheritance + Encapsulation ----------
class SavingsAccount(Account):
    def __init__(self, account_num, balance=0):
        self.account_num = account_num
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        print(f"{amount} Deposited! New Balance: {self.__balance}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient Balance")
        self.__balance -= amount
        print(f"{amount} Withdrawn! New Balance: {self.__balance}")

    def getBalance(self):
        return self.__balance


# --------- Main Program ----------
try:
    # Account number validation
    while True:
        acc_num = input("Enter Your Account Number: ")
        if acc_num.isdigit():
            break
        else:
            print("Invalid Account Number (digits only)")

    account = SavingsAccount(acc_num)

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Balance\n0. Exit")
        choice = input("Choose option: ")

        try:
            if choice == "1":
                amt = int(input("Enter amount to deposit: "))
                account.deposit(amt)

            elif choice == "2":
                amt = int(input("Enter amount to withdraw: "))
                account.withdraw(amt)

            elif choice == "3":
                print("Current Balance:", account.getBalance())

            elif choice == "0":
                print("Thank you!")
                break

            else:
                print("Invalid choice")

        except ValueError as e:
            print("Error:", e)

except Exception as e:
    print("Fatal Error:", e)

