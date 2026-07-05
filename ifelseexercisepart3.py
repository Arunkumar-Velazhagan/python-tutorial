score=int(input())
if(score<35):
    print("poor Student")
elif(score>35 and score<70):
    print("average student")
elif(score>70 and score<100):
    print("good student")
else:
    print("Invalid number")


a=int(input("A:"))
b=int(input("B:"))
operation=input("add/sub/mul/div/")
if(operation=="add"):
    print(a+b)
elif(operation=="sub"):
     print(a-b)
elif(operation=="mul"):
     print(a*b)
elif(operation=="div"):
    print(a/b)
else:
    print("Invalid operation")
