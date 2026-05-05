message="This is a warning "
#upper and lower
print(message.upper()*10)
print(message.lower()*10)
#strip
print(message.strip()*2)
#repetition
print(message*10)
#REPLACE
print(message.replace("warning","Error"))

name='''darshan said "hello"
thanush said "hello"
'''
print(name)
#shows the length of the message
print(len(message))

name="Thanush"
print(name[1]) #index=position-1

name="Thanush"
print(name[2:7]) #slicing 
print(name[-2]) #backward indexing
print(name[::3])#start end and skip
