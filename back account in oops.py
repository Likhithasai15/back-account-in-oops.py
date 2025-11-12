print("🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹")
balance =10000
class Account:
    def __init__(self,account_name,balance):
        self.account_name = account_name
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        print(f"you deposited {amount} to {self.balance}")
    def withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"you withdrawn {amount} to {self.balance}")
        else:
            print("you do not have enough money")
    def check_balance(self):
        print(self.balance)
c1= Account("union bank",2000)
c1.deposit(100)
c1.withdraw(2000)
c1.check_balance()
print(c1)
print("🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹🔹")