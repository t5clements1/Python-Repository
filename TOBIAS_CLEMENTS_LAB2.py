class BankAccount:
    # DONE: Define BankAccount class
    def __init__(self, name, checking_balance, savings_balance):
# DONE: Define constructor with parameters to initialize instance attributes
        self.name = name
        self.checking_balance = checking_balance
        self.savings_balance = savings_balance
# DONE: Define deposit_checking() method
    def deposit_checking(self, amount):
        if amount > 0:
            self.checking_balance = self.checking_balance + amount
# DONE: Define deposit_savings() method
    def deposit_savings(self, amount):
        if amount > 0:
            self.savings_balance = self.savings_balance + amount
# DONE: Define draw_checking()  method
    def withdraw_checking(self, amount):
        if amount > 0 and self.checking_balance - amount > 0:
            self.checking_balance = self.checking_balance - amount
# Done: Define withdraw_savings()  method
    def withdraw_savings(self, amount):
        if amount > 0 and self.savings_balance - amount > 0:
            self.savings_balance = self.savings_balance - amount
# DONE: Define transfer_to_savings() method
    def transfer_to_savings(self, amount):
        if amount > 0 and self.checking_balance - amount > 0:
            self.checking_balance -= amount
            self.savings_balance += amount



#Demo code
account = BankAccount("Mickey", 500.00, 1000.00)
account.checking_balance = 500
account.savings_balance = 500
account.withdraw_savings(100)
account.withdraw_checking(100)
account.transfer_to_savings(300)
print(account.name)
print(f'${account.checking_balance:.2f}')
print(f'${account.savings_balance:.2f}')