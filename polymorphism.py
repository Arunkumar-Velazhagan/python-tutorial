class Animal():
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("dog barks")
class bird(Animal):
    def sound(self):
        print("bird sing")   
obj1=Dog()
obj1.sound() 
obj2=bird()
obj2.sound()

