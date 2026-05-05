class database:
    def __init__(self):
        self.storage={}
    def write(self,key,value):
        self.storage[key]=value
    def read(self,key):
        if key in self.storage:
            print(self.storage[key])
        else:
            print("It is not found in the dictionary")
data=database()
data.write("Thanush","kayarthodi")
data.read("Thanush")
