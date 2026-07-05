class teacher:
    def __init__(self,name,regno):
        self.name=name
        self.regno=regno
    def display(self):
        print("Name:",self.name)   
        print("regno:",self.regno) 
t1=teacher("arunkumar","1")
t1.display()
t2=teacher("velu","2")
t2.display()


class calculator:
    def __init__(self,a,b):
        self.num1=a
        self.num2=b
    def display(self):
        print("add:",self.num1+self.num2)
        print("sub:",self.num1-self.num2)
        print("mul:",self.num1*self.num2) 
        print("div:",self.num1/self.num2)
c1=calculator(10,2) 
c1.display()       

                  