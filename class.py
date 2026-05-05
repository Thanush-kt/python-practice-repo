class car:
    def __init__(self,model,brand):
        self.model=model
        self.brand=brand
    def methods(self):
        print(f"car model{self.model} and car brand{self.brand}")
my_car=car("brezza","suzuki")
my_car.methods()


# Create a class Student with attributes name and age.
# Create a method to display the student details.
class students:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"The name of the student is {self.name} and age his {self.age}")
student=students("Thanush",21)
student.display()
        
# Create a class Book with attributes title and author.
# Create a method show_book() that prints the book details.
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def showbook(self):
        print(f"The name of the title {self.title} and the author {self.author}")
my_book=Book("mahabharatha","Krishna Dvaipayana Vyasa")
my_book.showbook()

# Create a class Laptop with attributes
# brand
# price
# Create a method to display laptop information.
class laptop:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display_info(self):
        print(f"The brand of the laptop is {self.brand} and the price is {self.price}")
lap=laptop("lenovo","55000")
lap.display_info()

# Create a class BankAccount with attributes:
# account_holder
# balance
# Create methods:
# deposit(amount)
# withdraw(amount)
# display_balance()
# Condition: Withdrawal should not happen if the balance is insufficient.
class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("The deposited amount is",self.balance)
    def withdraw(self,amount):
        if amount>self.balance:
            print("Insufficient balance")
        else:
            self.balance=self.balance-amount
            print("Amount withdrawn:",amount)
    def display_balance(self):
        print(f"Account Holder:{self.account_holder}")
        print(f"Current balance:{self.balance}")
my_account=BankAccount("Thanush",1000)
my_account.deposit(0)
my_account.withdraw(6000)
my_account.display_balance()



# name
# marks1
# marks2
# marks3
# Create methods:
# total_marks()
# average_marks()
# display_result()
class student:
    def __init__(self, name, marks1 , marks2, marks3):
       self.name = name
       self.marks1 = marks1
       self.marks2 = marks2
       self.marks3 = marks3
    def total_marks(self):
        total=self.marks1+self.marks2+self.marks3
        print(f"The total mark is:{total}")
    def average_marks(self):
        average=(self.marks1+self.marks2+self.marks3)/3
        print(f"The average mark is:{average}")
my_student=student("Thanush",23,56,47)
my_student.total_marks()
my_student.average_marks()

# Create a class Employee with attributes:
# name
# salary
# Create methods:
# yearly_salary()
# display_employee()
class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def yearly_salary(self):
        yearly=self.salary*12
        print(f"The yearly salary is {yearly}")
emp=employee("Thanush",67000)
emp.yearly_salary()


# Create a class ShoppingCart with attributes:
# item_name
# price
# quantity
# Create methods:
# total_price()
# display_iem()

class shoppingcart:
    def __init__(self,item_name,price,quantity):
        self.item_name=item_name
        self.price=price
        self.quantity=quantity
    def total_price(self):
        if self.quantity==1:
            print(f"{self.price}")
        else:
            print(f"{self.quantity*self.price}")
cart=shoppingcart("shoe",600,3)
cart.total_price()

#voting system
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def check_eligibility(self):
        if self.age>=18:
            print("Eligible to vote")
        else:
            print("not Eligible")
my_vote=person("Thanush",11)
my_vote.check_eligibility()

#TrainTicket system
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def check_eligibility(self):
        if self.age>=18:
            print("Eligible to vote")
        else:
            print("not Eligible")
my_vote=person("Thanush",11)
my_vote.check_eligibility()


class Employee:
    def __init__(self,name,desigantion,salary=30000):
        self.name=name
        self.designation=desigantion
        self.salary=salary
    def display(self):
        print(f"The name of the employee is {self.name} and the designation is {self.designation} and the salary of the employee is {self.salary}")
        
emp_detail1=Employee("Thanush","softwareEngineer")
emp_detail2=Employee("rohan","DataAnalyst")
emp_detail3=Employee("mohan","webdeveloper")
emp_detail4=Employee("sreeju","developer")
emp_detail3.display()
emp_detail4.display()
emp_detail1.display()
emp_detail2.display()

