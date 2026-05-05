#Check if "price" exists in the car dictionary.
car = {"brand": "Toyota", "model": "Innova", "year": 2022}
if "price" in car:
    print("price is not foound in the dictionaries")
else:
    print("price is not found in the dictionaries")


#Basic Dictionary Operations:
#Create a dictionary to store information about 5 cities in Karnataka and their famous dishes.
#Add a new city and its dish to the dictionary.
#Update the dish for Bengaluru.
#Remove one city from the dictionary.
#Use the keys() method to print all city names in the dictionary.
#Use the values() method to print all dishes in the dictionary.
cities={
    "dharwad":"peda",
    "bengaluru":"masalapuri",
    "sullia":"gloibaje",
    "manglore":"rotti",
    "puttur":"dosa"
}

cities["madikeri"]="wine"
print(cities)
print("after updating...")
cities["bengaluru"]="soop"
print(cities)
print("Removing one city banglore....")
del cities["bengaluru"]
print(cities)
print("printing only the keys...")
print(cities.keys())
print(cities.values())


#Nested Dictionary Practice (Simple for now):
#Create a dictionary to store details of two of your friends, including their names, favorite subject, and favorite food.
#Access and print the favorite food of one friend.

student1={
    "name":"Thanush",
    "age":21,
    "food":"dosa"
}
student2={
    "name":"Thanush",
    "age":21,
    "food":"pizza"
}
print(f"The favorite food is:{student1["food"]}")
