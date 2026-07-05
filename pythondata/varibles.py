25
print(25)

x=10
y=5
print(x+y)

#integer
a=10
print(type(a))

#string 
a="arunkumar"
print(type(a))

#float
a=100.00
print(type(a))

#Boolean
a=True
b=False
print(type(a))
print(type(b))

#none
address=None
print(type(address))

#varibles scope : They are Four types of varibles scope are in:
#local variable
#enclosing variable
#global variable
#built in variable

#local variable
def food():
    food="Biriyani"   
    print("your order is:",food)
food()

#enclosing variable
def card():
    discount=20
    def checkout():
        print("applying discount:",discount)
    checkout()
card()

#global variable
user_id="Arunkumar1234"
def suthise():
    print("welcome to:",user_id)
def jagan():
    print("wecome to:",user_id)
suthise()
jagan()

#built in variable
delivery_partner="Swiggy"
def hotel():
    item="Biriyani"
    def order_now():
        quantity=2
        print(f"{quantity} {item} using {delivery_partner}")
    order_now()
hotel()

#Type casting
a="10"
b="5"
print(int(a)+int(b))

a="10"
b="5"
print(a+b)

a=int("10")
b=int("5")
print(a+b)







