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

    #sum of Natural Numbers
    n=int(input("Enter the number: "))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(f"The sum of the number {n} is {sum}")

#Count Even and Odd Numbers
# Take 6 numbers from the user.
even_count=0
odd_count=0
for i in range(6):
    num=int(input("Enter the numbers: "))
    if num%2==0:
        even_count=even_count+1
    elif num%2!=0:
        odd_count=odd_count+1
    print("It is the even number",even_count)
    print("It is the odd number",odd_count)
   


students=["Thanush","rohan","mohith"]
marks=[21,44,56]
students_lists={}
for i in range(3):
    students_lists[students[i]]=marks[i]
print(students_lists)

student_lists={"Name":"Thanush","rollno":21,"dob":2005}
for student in student_lists.items():
 print(student)



