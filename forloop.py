#Write a program to find the factorial of a number using a for loop.
factorial=1
num=int(input("Enter the number: "))
for i in range(1,num+1):
    factorial=factorial*i
print(f"The factorial of the number {num} is {factorial}")

#Count Uppercase, Lowercase, and Digits
#Take a string input from the user and count:
#Number of uppercase letters
#Number of lowercase letters
#Number of digits
#Use a for loop to iterate through the string.
input=input("Enter the string: ")
uppercase_count=0
lowercase_count=0
for ch in input:
    if ch.isupper():
        uppercase_count=uppercase_count+1
    elif ch.islower():
        lowercase_count=lowercase_count+1
print("Number of uppercase letters",uppercase_count)
print("Number of lowercase letters",lowercase_count)

#Take a string input from the 
# user and count: Number of vowels 
# Number of consonants Number of special 
# characters (anything that is not a letter)
text=input("Enter the strings: ")
vowels=0
consonants=0
specialcharacter=0
for ch in text:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels=vowels+1
        else:
            consonants=consonants+1
else:
    specialcharacter=specialcharacter+1
    print("number of vowels",vowels)
    print("number of consonants",consonants)
    print("number of specialcharacter",specialcharacter)