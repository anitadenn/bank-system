# create a bank account system 
# that allows users to create account, 
# withdraw money, deposit money and check their balances using OOP


class BankAccount:

    is_active = True

    def __init__(self, balance, account_name, account_number):
        self.balance = balance
        self.account_name = account_name
        self.account_number = account_number

    def withdraw(self, amount):
        if self.balance >= amount:  
            self.balance -= amount
            print(f"You have sucessfully withdrawn N{amount} from your account")
        else:
            print(f'Insufficient funds')

    def deposit(self, amount):
        self.balance += amount 
        print(f"you have successfully deposited N{amount} into your account")
        
    def check_balance(self):
        print(f"Your balance is N{self.balance}")

        


user1 = BankAccount(50000,"Anita Dennis", 1234567894)
user2 = BankAccount(2000000, "James Bond", 4570000022)
user3 = BankAccount(800, "Mercy Nduka", 8782200111)




print(user1.is_active)
print(user1.balance)
print(user1.account_name)
print(user1.account_number)

user1.withdraw(5000)
user1.deposit(3000)
user1.deposit(400)
user1.withdraw(30000)

user2.withdraw(100000)
user2.withdraw(6000)

user3.withdraw(100)

user1.check_balance()
user2.check_balance()
user3.check_balance()















