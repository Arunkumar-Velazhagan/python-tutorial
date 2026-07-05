class student:
    def __init__(self):
         self.name="arun"
         self.regno="22312056"
 
    def display(self):
         print("My name:",self.name) 
         print("My age:",self.regno) 
s1=student()
s1.display()  


class fruit:
    def __init__(self,col):
       self.color=col
apple=fruit("red")    
print(apple.color)       
     