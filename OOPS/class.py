class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed
    
#self refers to the current object. It’s how an object keeps track of its own data
doggy = Dog("jacky","Lamb")
print(doggy.name)
print(doggy.breed)