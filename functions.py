#Tables using functions
def tables(num):
     for i in range(1,11):
          print(f"{num}x{i}={num*i}")
tables(5)
tables(6)
tables(10)
#sorting using lambda
students=[
    {"name":"Thanush","marks":76},
    {"name":"joy","marks":56},
    {"name":"rubby","marks":36}
]
students.sort(key=lambda x: x["marks"],reverse=True)
print(students)

#  Write a function that accepts any number of arguments and returns their average.
def find_average(*numbers):
     total=sum(numbers)
     count=len(numbers)
     average=total/count
     return average
result=find_average(10,23,33,54,45,67)
print("The average is",result)

# Write a recursive function that calculates the sum of the first n numbers.
def sum_numbers(numbers):
    if numbers==1:
        return 1
    else:
        return numbers+sum_numbers(numbers-1)
result=sum_numbers(8)
print("The sum of the number is",result)