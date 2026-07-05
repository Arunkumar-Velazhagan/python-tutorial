num=int(input("enter a number or letter:"))
digit=0
while num!=0:
    num //= 10
    digit=digit+1
print("Number of digits:", digit)

# methods  2
num=555555555
digit=len(str(num))
print("Number of digits:",digit)