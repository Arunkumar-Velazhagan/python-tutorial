class grandpa():
    def phone(self):
      print("granpa phone")
class dad(grandpa):
    def money(self):
       print("dads money")
class son(dad):
    def laptop(self):
       print("sons laptop") 
obj=son()
obj.laptop() 
obj.money() 
obj.phone()        