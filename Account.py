class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def credit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Credited {amount}. New balance: {self.balance}")
        else:
            print("Invalid amount.")

    def debit(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Debited {amount}. Remaining balance: {self.balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def check_balance(self):
        print(f"Account {self.account_number} balance: {self.balance}")
        return self.balance

acc = Account("GL-101", 5000)
acc.credit(1500)
acc.debit(2000)
acc.check_balance()