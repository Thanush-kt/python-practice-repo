#Take a single character as input and check whether it is:
#Alphabet
#Digit
#Special character

ch=input("Enter the character: ")
if(len(ch)==1):
    if ch.isalpha():
        print("It is alphabet")
    elif ch.isdigit():
        print("It is a digit")
    else:
        print("It is a special character")
else:
    print("It must be only one character")
    
#Take account balance and withdrawal amount:
#if withdrawal > balance → Print "Insufficient funds"
# If withdrawal <= balance → Deduct and print remaining balance
Acc_balance=2000
withdrawal=int(input("Enter the withdrawal amount: "))
Total_amount=Acc_balance-withdrawal
if withdrawal>Acc_balance:
    print("Insufficient balance")
elif withdrawal<=Acc_balance:
    print("Remaining balance is",Total_amount)

#Largest of Three Numbers
#Take three numbers and print the largest among them.
a=int(input("Enter the number1: "))
b=int(input("Enter the number2: "))
c=int(input("Enter the number3: "))
if a>=b and a>=c:
 print("a is the largest")
elif b>=a and b>=c:
 print("b is the largest")
else:
 print("c is the largest")

#Grade Calculator
#Take marks as input and print grade based on:
marks=int(input("Enter the marks: "))
if marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=50:
    print("Grade C")
else:
    print("Fail")

#Take two numbers and one operator (+, -, *, /). Perform the operation using if-elif-else.
num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))
operator=input("Enter the operator(+,-,*,/): ")
if operator=="+":
    print("Result is:",num1+num2)
elif operator=="-":
    print("Result is:",num1-num2)
elif operator=="*":
    print("Result is:",num1*num2)
elif operator=="/":
     if num2!=0:
        print("Result is:",num1/num2)
     else:
         print("Division by zero is not allowed")
else:
    print("invalid operator")
  


