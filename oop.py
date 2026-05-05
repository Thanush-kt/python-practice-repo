#Encapsulation
# Encapsulation:

# Create a BankAccount class with private attributes for account_number and balance.
# Add methods to check balance, deposit, and withdraw funds.
# Try accessing the balance directly and observe the result.
class bankAccount:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance
    def check_balance(self):
        print(f"Balance:{self.balance}")
    def deposit(self,amount):
            self.balance=self.balance+amount
            print(f"Deposited amount:{amount} the total balance is :{self.balance}")
    def withdraw(self,amount):
        self.balance=self.balance-amount
        print(f"withdraw amount{amount} total balance is:{self.balance}")
acc=bankAccount(555555,5411)
acc.check_balance()
acc.deposit(500)
acc.withdraw(400)

# Abstraction:

# Design a Phone class with methods to call_contact and take_picture. Abstract away any internal processing details and focus on creating a user-friendly interface.
class phone:
    def call_contact(self,contact):
        print(f"calling {contact}")
    def take_picture(self):
        print("Clicking pictures")
ph=phone()
ph.call_contact(8073510043)
ph.take_picture()

# Inheritance:

# Create a base class Vehicle with a start method. Then 
# create a subclass Bike with an additional ride() method.
# Demonstrate how the Bike can use both start and ride.

class vehicle:
    def start(self):
        print("starting")
class Bike(vehicle):
    def ride(self):
        print("Riding")
b=Bike()
b.ride()
b.start()
