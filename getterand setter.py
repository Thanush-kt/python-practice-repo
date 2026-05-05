class student:
    def __init__(self,marks):
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        if marks > 0:
            self.__marks=marks
        else:
            print("Invalid marks")
s=student(45)
print(s.get_marks())
s.set_marks(-1)
print(s.get_marks())



class Employee:
    def __init__(self,name,emp_id):
        self.__name=name
        self.__emp_id=emp_id
    def get_name(self):
        return self.__name
    def set_name(self,name):
        self.__name=name
emp=Employee("Thanush",33665)
print(emp.get_name())
emp.set_name("joy")
print(emp.get_name())

#Method overloading

class calculator:
    def multiply(self,a,b,c=1):
        print(a*b*c)
calc=calculator()
calc.multiply(5,4,4)

#method overriding
class shape:
    def draw(self):
        print("Drawing shape")
class circle(shape):
    def draw(self):
        print("Drawing circle")
c=circle()
c.draw()
