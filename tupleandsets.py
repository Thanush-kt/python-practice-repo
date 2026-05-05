#find the second largest element in a tuple
my_tuples=(10,50,40,70,5)
unique=list(set(my_tuples)) #remove the duplicate elements and make the tuples into the lists
print(unique)
unique.sort()#lists are arranged in ascending order
print(unique)
second_largest=unique[-2]
print(second_largest)

#check whether the given element exists in a tuple
my_tuples=(10,2,30,4,6)
elements=3
if elements in my_tuples:
    print("Element exists in a tuple")
else:
    print("Element does not exists in a tuple")

#Take 5 numbers from the user and store them in a tuple.
numbers=[]
for i in range(5):
    num=int(input("Enter the numbers:"))
    numbers.append(num)
    intotuple=tuple(numbers)
    print("The tuple is:",intotuple)

#Convert a tuple into a list and add a new element.
my_tuple=(1,2,3,4,5)
print(my_tuple)
lists=list(my_tuple)
print(lists)
lists.append(10)
print(lists)

#Slice a tuple to extract elements from index 1 to 3.
my_tuple=(1,2,3,4,5)
print(my_tuple[1:4])

#remove the duplicate values without using the set()
my_tuple=(1,2,3,4,5,2,3)
new_tuple=tuple(dict.fromkeys(my_tuple))#dict.fromkeys removes the duplicate tuple
print(new_tuple)

#sets
#Take 5 numbers as input from the user and store them in a set.
numbers=[]
for i in range(5):
    num=int(input("Enter the numbers: "))
    numbers.append(num)
    sets=set(numbers)
    print("The set is",sets)