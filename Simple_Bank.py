class Account:
    def __init__(self,owner,inital_blance=0):
        self.Owner=owner
        self.balance=inital_blance
    def deposit(self, amount):
        if amount>0:
            self.balance+=amount
    def withdraw(self,amount):
        if amount>0:
            if amount>self.balance:
                print("no mony")
            else:
                self.balance-=amount
                print("ok")
    def get_balance(self):
        return self.balance
class SavingsAccount(Account):
    def __init__(self, owner, interest_rate, inital_blance=0):
        super().__init__(owner, inital_blance)
        self.interest=interest_rate
    def apply_interest(self):
        self.balance+=(self.balance*self.interest)
class CheckingAccount(Account):
    def __init__(self, owner, inital_blance=0,overdraft_limit=100):
        self.limit=overdraft_limit
        super().__init__(owner, inital_blance)
    def withdraw(self,amount):
        if amount>0:
            if amount>self.balance + self.limit:
                print("no mony")
            else:
                self.balance-=amount
                print("ok")
# --- Your Account, SavingsAccount, and CheckingAccount classes go here ---


# --- Phase 4: Program Execution ---
print("--- Testing Standard Account ---")
acc1 = Account("Arya", 500)
acc1.withdraw(200)       # OK (Balance: 300)
acc1.withdraw(400)       # Fails: Insufficient funds!
print(f"Arya's final balance: ${acc1.get_balance()}")


print("\n--- Testing Savings Account ---")
acc2 = SavingsAccount("Sara", 0.05, 1000) # 5% interest, 1000 balance
acc2.apply_interest()    # Interest applied (Balance: 1050)
acc2.withdraw(100)       # OK (Balance: 950)
print(f"Sara's final balance: ${acc2.get_balance()}")


print("\n--- Testing Checking Account ---")
acc3 = CheckingAccount("Nima", 200, 100) # 200 balance, 100 overdraft
acc3.withdraw(150)       # OK (Balance: 50)
acc3.withdraw(100)       # OK (Balance: -50) - Used overdraft
acc3.withdraw(100)       # Fails: Insufficient funds. (Only 50 left in overdraft)
print(f"Nima's final balance: ${acc3.get_balance()}")