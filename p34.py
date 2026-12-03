class Bank:
    def __init__(self, accno, name, type, balance):
        self.accno = accno
        self.name = name
        self.type = type
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display(self):
        print("Account Number:", self.accno)
        print("Name:", self.name)
        print("Account Type:", self.type)
        print("Balance:", self.balance)


b = Bank(101, "Ravi", "Savings", 5000)

b.display()
b.deposit(2000)
b.withdraw(1000)

print("Final Balance:", b.balance)