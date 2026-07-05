age=30
if age>=30:
    print("you can vote")
else:
    print("you cannnot vote")
"""
marks=int(input("Enter the marks:"))
if marks>=90:
    print("Grade S")
elif marks>=80:
    print("Grade A")
elif marks>=70:
    print("Grade B")
elif marks>=60:
    print("Grade C")
elif marks>=50:
    print("Grade D")
elif marks>=40:
    print("Grade E")
else:
    print("Fail")
"""
#Nested if else
age=38
has_license="yes"
if age>=18:
    if has_license=="yes":
        print("you can drive")
    else:
        print("you cannot drive")
print("you are too young to drive")

"""signal=input("Enter the signal color:")
if signal.lower()=="red":
    print("Stop")
elif signal.lower()=="yellow":
    print("listen")
else:
    print("go")
"""
recharge_amount=200
data_balance=1.5
if recharge_amount>=399 or data_balance>=1.5:
    print("you are eligible for bonus")
else:
    print("you are not eligible for bonus")
order_amount=1000
days="Sat"
membership="sold"
if(order_amount>=1000 and days.lower() in["sat","sunday"]) or membership=="no":
    print("you are 20% discount")
else:
    print("you are not 20% discount")


