#Multiplication Table
num=int(input("Enter the number: "))
i=1
while i<=10:
    mul=num*i
    print(f"{num}*{i}={mul}")
    i=i+1

#Sum of First n Natural Numbers
n=int(input("Enter the number: "))
sum=0
i=1
while i<=n:
    sum=sum+i
    i=i+1
print(f"The sum of the first {n} natural number is {sum}")

#Take a number from the user and count how many digits it has using a while loop.
num=int(input("Enter the number: "))
count=0
if num<0:
    num=num-1
elif num==0:
    count=1
else:
    while num>0:
        num=num//10
        count=count+1
print("The count of the numbers are",count)

#reversing
num=int(input("Enter the number: "))
reverse=0
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
print("The reversed number is:",reverse)

#Find the factorial number
#check the number is palindrome or not
num=int(input("Enter the number: "))
reverse=0
original=num
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
if original==reverse:
    print("It is the palindrome number")
else:
    print("It is not a palindrome number")

#Write a program that simulates a bus ticket booking system. The bus has 8 seats. Each time a seat is booked, the available seats decrease. When there are
#  no seats left, the loop stops and displays a message 
# saying "All seats are booked."
busseat=8
while busseat>0:
    booking=input("Do you want to book the seats(yes/no): ")
    print("Available busseats are",busseat)
    if booking.lower()=="yes":
        print("Booking successful")
        busseat=busseat-1
        print(busseat)
    elif booking.lower()=="no":
        print("Thankyou visit,Again")
        break
    else:
        print("Invalid, Type only (yes/no)")
if busseat==0:
    print("All the seats are full")

#Write a program that counts down from 10 to 1 
# using a while loop and prints "Happy New Year!" 
# after the countdown is over.
count=10
while count>=1:
    print(count)
    count=count-1
print("HAPPY NEW YEAR!")

#using break statements 
#  Keep asking the user to enter a number. Stop the program if the user enters 0.
while True:
    num=int(input("Enter the numbers>> "))
    if num==0:
        print("You have entered the number 0 then the program stops")
        break
    print("Try something with other numbers")

    #using continue statements 
    # Print numbers from 1 to 10, but skip multiples of 3.
    for i in range(1,11):
    if i%3==0:
        continue
    print(i)
#using both break and continue
for i in range(1,11):
    if i==8:
        break
    if i%3==0:
        continue
    print(i)