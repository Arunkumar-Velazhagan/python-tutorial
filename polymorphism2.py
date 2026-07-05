class Person():
    def __init__(self,name):
        self.name=name
class Student(Person) :
    def __init__(self,grade): 
        print(grade)
s1=Student("S")  
p1=Person("arun")      
