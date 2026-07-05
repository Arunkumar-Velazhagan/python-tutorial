num=int(input("Enter a number:"))
binaryvalue=num
decimalvalue=0
base=1
while num>0:
    rem=num%10
    decimalvalue=decimalvalue+rem*base
    num=num//10
    base=base*2
print("The binary is {}\nDecimal is {}".format(binaryvalue,decimalvalue))