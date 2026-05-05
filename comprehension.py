# Create a list of Kannada foods. Use list comprehension to create a new list where each food name is in uppercase.
foods_lists=["gobi","masalpuri","dosa","idli"]
list=[foodlist.upper() for foodlist in foods_lists]
print(list)

# Create a list of numbers from 1 to 10. Use list comprehension to generate a list of their squares.
lists=[1,2,3,4,5,6,7,8,9,10]
squares=[list**2 for list in lists]
print(squares)

# Create a dictionary of 5 items with their prices. Write a program that calculates the total price of all items using a for loop.
items={"gobi":50,
       "dosa":60,
       "panipuri":40,
       "soop":100,
       "soya":50,
      }
total=0
for item in items.values():
    total=total+item
print(total)

    # Create a list of 3 dictionaries, where each dictionary contains the name, age, and marks of a student. Loop through the list and print each student's information
students=[
    {"name":"Thanush","age":21,"marks":85},
    {"name":"rohan","age":21,"marks":85},
    {"name":"sahil","age":21,"marks":85},
     ]
for student in students:
    print("Name:",student["name"])
    print("age:",student["age"])
    print("marks:",student["marks"])

    # Create a dictionary where the keys are Kannada cities, and the values are their populations. Use dictionary comprehension to filter out cities with populations below 10 lakhs.
    cities = {
    "Bengaluru": 84,
    "Mysuru": 11,
    "Hubballi": 9,
    "Mangaluru": 5
}
for name,populations in cities.items():
    if populations>10:
        print(name,populations)

#         Write a Python program that takes a list of lists (a 2D list) as input and:

# Prints the entire matrix row by row.
# Prints the sum of each row in the matrix.
