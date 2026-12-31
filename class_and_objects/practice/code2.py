# Bank account (8 min)
# Create a BankAccount class with:
# - A constructor accepting account holder name and balance.
# - A deposit() method.
# - A withdraw() method that prevents withdrawing more than the available balance.
# - A show_balance() method.
# Create two accounts and verify that changing one account's balance does not affect the other.


class BankAccount:


    def __init__(self,name, balance):


        self.name = name

            
        self.balance = balance

        if self.balance<=0:
            self.balance = 0

    def deposit(self, amount):

        if amount<0:
            print("You asshole")
            amount=0

        self.balance += amount

    def withdraw(self, amount):

        if amount<0:
            print("You asshole")
            amount=0

        if amount <= self.balance:
            self.balance -= amount

    def show_balance(self):

        print(f"User Balance {self.name} = {self.balance}")


u1 = BankAccount("Namit", 1000)
u2 = BankAccount("Mehak", 1000)
u3 = BankAccount("Ass", -1000)

u1.deposit(500)
u1.deposit(-500)

u2.withdraw(1000)

u1.show_balance()
u2.show_balance()
u3.show_balance()




        

