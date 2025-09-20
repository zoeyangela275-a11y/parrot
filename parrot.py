class Parrot:
    #instance attribute
    def __init__ (self, name ,age):
     self.name = name
     self.age = age
    #instance method
    def sing(self,song):
        return "{} sings {}".format(self.name,song)
    def dance(self):
        return "{} now dancing".format(self.name)
    #instantiate the object
blu = Parrot("blu",10)
    #call our instance call methods
print(blu.sing("'Happy'"))
print(blu.dance())