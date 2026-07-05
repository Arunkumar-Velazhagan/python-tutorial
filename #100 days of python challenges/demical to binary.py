decimal=16
num=decimal
binary=""
while decimal>0:
    rem=decimal%2
    binary=str(rem)+binary
    decimal=decimal//2
print("The Decimal Number is {}\nThe Binary Number is {}".format(num,binary))
