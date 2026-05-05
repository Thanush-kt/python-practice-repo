#logical operator
#Write a Python program that takes two numbers as input from the user and checks if:
#Both the numbers are greater than 10 using and operator
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
if(num1>10 and num2>10):
    print("Both the numbers are greater than 10")
else:
    print("Both the numbers are not greater than 10")

    #Atleast one of the number is less than 5 using or operators
    num1=int(input("Enter the first number"))
    num2=int(input("Enter the second number"))
    if(num1<5 or num2<5):
        print("Atleast one of the number is less than 5")
    else:
        print("Neither numbers are less than 5")

#The first number is not greater than the second (using not).
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
if not(num1>num2):
    print("number 1 is not greater than number 2")
else:
    print("number1 is greater than number2")

#Comparison Operator Challenge: Create a Python program that asks the user for their age and prints:
#"You are an adult" if the age is greater than or equal to 18.
#"You are a minor" if the age is less than 18.
#Use >= and < comparison operators.
age=int(input("Enter the age of the person: "))
if(age>=18):
    print("you are an adult person")
else:
    print("you are minor person")

    
#Membership Operator Exercise: Write a Python program that:
#Takes a string as input from the user.
#Checks if the letter 'a' is in the string (using in).
name=input("Enter a string")
if 'a' in name:
    print("the string has letter a")
else:
    print("the string does not contain letter a")
    

#Checks if the string doesn't contain the word "Python" (using not in).
name=input("Enter a string")
if 'python' in name:name=input("Enter a string")
if 'python' in name:
    print("the string contains the word python")
else:
    print("the string does not contain the word python")name=input("Enter a string")

#Bitwise Operator Task: Given two integers, write a Python program that:
#Prints the result of a & b, a | b, and a ^ b.
#Shifts the bits of a two positions to the left (a << 2).
#Shifts the bits of b one position to the right (b >> 1).
# Bitwise AND
a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
print("a & b =",a&b)

#biwise OR
a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
print("a | b =",a|b)
# Bitwise XOR
print("a ^ b =", a ^ b)

# Left shift a by 2 positions
print("a << 2 =", a << 2)

# Right shift b by 1 position
print("b >> 1 =", b >> 1)
 