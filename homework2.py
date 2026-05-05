#string manipulation exercise
greeting=" Hello how are you! "
print(greeting.upper())
print(greeting.lower())
print(greeting.replace(" ","_"))#space is replaced by the underscore
print(greeting.strip())#strip() is used to remove the spaces

#character counter

user="Hello world!"
print(len(user)) #This shows the length of the string

#escape sequence 
input="how are you Thanush \\ how was the day going"
print(input)

#sort and reverse
l=[1,45,2,34,12]
print(l)
l.sort(reverse=True)
print(l)