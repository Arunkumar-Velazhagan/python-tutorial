#nstance vs static vs class method
class Arun:
    def instance_method(self):
        print("It is called instancemethod")
    @classmethod
    def class_method(cls):
        print("It is called classmethod")
    @staticmethod
    def static_method():
        print("It is called staticmethod")
a1=Arun()
a1.instance_method()
Arun.class_method()
Arun.static_method()


class Math:
    def add(x,y):
        return x+y
print(Math.add(10,5))


class Employee:
    company="TCS"
    @classmethod
    def change_company(cls,new_name):
        cls.company=new_name
Employee.change_company("Google")
print(Employee.company)

class Employee:
    company="Google"
    @classmethod
    def change_company(cls,new_name):
        cls.company=new_name
    @staticmethod
    def try_change_company(new_name):
        company=new_name
Employee.change_company("Zoho")
print(Employee.company)
