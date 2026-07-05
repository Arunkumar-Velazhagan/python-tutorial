"""#Single Inheritance
class dad:
    def house(self):
        print("white house")
class son(dad):
    def factory(self):
        print("factory")
s1=son()
s1.factory()
s1.house()

#multiple inheritance
class dad:
    def bike(self):
        print("this is a daddy bike")
class mom:
    def scooter(self):
        print("this is a mommy scooty")
class daughter(dad,mom):
    def car(self):
        print("this is my car")
d1=daughter()
d1.car()
d1.scooter()
d1.bike()"""

"""#multilevelinheritance
class arun:
    def samsung(self):
        print("I am using samsung mobile")
class jagan(arun):
    def mac(self):
        print("This is a mac")
class suthise(jagan):
    def laptop(self):
        print("this is a laptop")
s1=suthise()
s1.laptop()
s1.mac()
s1.samsung()"""

#hierarchical inheritance
class dad:
    def shop(self):
        print("he was bought some fruits like orange and mango")
class son1(dad):
    def arun(self):
        print("give orange")
class son2(dad):
    def kumar(self):
        print("give mango")
s2=son2()
s2.kumar()
s2.shop()
s1=son1()
s1.arun()

#abstraction in oops
from abc import ABC,abstractmethod
class Teacher(ABC):
    @abstractmethod
    def school_topper(self):
        pass
    @abstractmethod
    def average(self):
        pass
    @abstractmethod
    def dall(self):
        pass
class Student(Teacher):
    def school_topper(self):
        print("arun is a  topper in theschool")
    def average(self):
        print("jagan is a average student in the school")
    def dall(self):
        print("varun is a dall student in the school")
s1=Student()
s1.school_topper()
s1.average()
s1.dall()

#class and Objects
class Student:
    def student(self):
        print("I am a student")
s1=Student()
s1.student()

class Employee:
    def __init__(self,emp_no,emp_name):
        self.emp_no=emp_no
        self.emp_name=emp_name
    def display(self):
        print(f"{self.emp_no} and {self.emp_name}.")
e1=Employee("arunkumar",123)
e1.display()
e2=Employee("Jagan",456)
e2.display

class Mobile_Shop:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def arun(self):
        print("I would like vivo")
    def suthise(self):
        print("I would like vivo")
m1=Mobile_Shop("vivo",19999)
m1.arun()
m1.suthise()

class dad:
    def house(self):
        print("white house")
    
class son(dad):
    
    def market (self):
        print("marketing")
s1=son()
s1.house()