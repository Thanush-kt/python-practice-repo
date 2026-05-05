from abc import ABC, abstractmethod

# Abstract class
class Employee(ABC):
    
    @abstractmethod
    def calculate_salary(self):
        pass


# Subclass
class Manager(Employee):
    
    def __init__(self, hours, rate_per_hour):
        self.hours = hours
        self.rate_per_hour = rate_per_hour

    def calculate_salary(self):
        salary = self.hours * self.rate_per_hour
        print("Salary:", salary)


# Create object
m = Manager(40, 500)
m.calculate_salary()

from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
class Car(vehicle):
    def start(self):
        print("Car starts with key")
class Bike(vehicle):
    def start(self):
        print("Bike starts with key")
C=Car()
C.start()
b=Bike()
b.start()

from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class CreditCard(Payment):
    def pay(self,amount):
        print("paid",amount,"using creditcard")
class UPI(Payment):
    def pay(self,amount):
        print("paid",amount,"using UPI")
c=CreditCard()
u=UPI()
c.pay(1000)
u.pay(500)

from abc import ABC,abstractmethod
class Employee(ABC):
    def calculate_salary():
        pass
class FullTimeEmployee(Employee):
    def __init__(self,salary):
        self.salary=salary
    def calculate_salary(self):
        print(f"Salary of the fulltime employees are {self.salary}")
class PartTimeEmployee(Employee):
    def __init__(self,hours,rate):
        self.hours=hours
        self.rate=rate
        self.salary=self.hours*self.rate
        
    def calculate_salary(self):
        print(f"The salary of the partTime Employee is:{self.salary}")
full=FullTimeEmployee(50000)
full.calculate_salary()
parttime=PartTimeEmployee(5,1000)
parttime.calculate_salary()