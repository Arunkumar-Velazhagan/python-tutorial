def great():
   print("Welcome to Arun")
great()

def add(a,b):
   print(a+b)
add(8,2)

def add(a,b):
   print(a+b)
result=add(8,2)
print(result)

def add(*args):
     total=0
     for num in args:
       total=total+num
     return total
print(add(1,2,2))

def create_profile(**kwargs):
    print("User Profile:")
    for key,value in kwargs.items():
       print(f"{key}:{value}")
create_profile(name="arun",age=20,job="full stack developer")



