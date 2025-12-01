# create a bank account system 
# that allows users to create account, 
# withdraw money, deposit money and check their balances using OOP
# it will inherit person class with info like name, dob, home address and nin, and have a method that print out user information
# also use make them private parameters and use getters and setters to access and assign value


class Person:
    def __init__(self, name, dob, address, nin):
        self.__name = name
        self.__dob = dob
        self.__address = address
        self.__nin = nin

    def get_name(self):
        return self.__name
    
    def get_dob(self):
        return self.__dob
    
    def get_address(self):
        return self.__address
    
    def get_nin(self):
        return self.__nin
    


    def set_name(self, name):
        self.__name = name

    def set_dob(self, dob):
        self.__dob = dob

    def set_address(self, address):
        self.__address = address

    def set_nin(self, nin):
        self.__nin = nin


    def print_user_info(self):
        print("\n===== USER INFORMATION =====")
        print(f"Name: {self.__name}")
        print(f"Date of Birth: {self.__dob}")
        print(f"Address: {self.__address}")
        print(f"NIN: {self.__nin}")


class BankAccount(Person):

    is_active = True

    def __init__(self, name, dob, address, nin ,balance, account_number):
        super().__init__(name, dob, address, nin)
        self.__balance = balance
        self.__account_number = account_number


    def get_account_number(self):
        return self.__account_number

    def get_balance(self):
        return self.__balance

    def set_account_number(self, new_acc):
        self.__account_number = new_acc


    # Bank ops

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Amount must be atleast 100")
        elif amount > self.__balance:
            print(f'Insufficient funds')
        else:
            self.__balance -= amount
            print(f"You have successfully Withdrawn N{amount}. New balance: N{self.__balance}")
            

    def deposit(self, amount):
        if amount < 0:
            print("Deposit amount must be at least N100")
        else:
            self.__balance += amount 
            print(f"you have successfully deposited N{amount} into your account")
        
    def check_balance(self):
        print(f"Your balance is N{self.__balance}")

        



user1 = BankAccount(
    name="James Ukamaka",
    dob="1990-05-22",
    address="Lagos main island",
    nin="A12345678",
    account_number="0011223344",
    balance=500
)

user2 = BankAccount(
    name="Anita Dennis",
    dob="1970-08-23",
    address="Abuja street",
    nin="4958883737",
    balance=4000000,
    account_number="0224567836"
)



user1.print_user_info()

user1.deposit(250)
user1.withdraw(100)
user1.withdraw(1000)
user1.check_balance()

print()

user2.print_user_info()
user2.deposit(500000)
user2.withdraw(699040)
user2.check_balance()
















