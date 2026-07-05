num=512
decimalvalue=0
base=1
while num:
    lastdigit=num%10
    num=int(num/10)
    decimalvalue=decimalvalue+lastdigit*base
    base=base*8
print("The decimal number is",decimalvalue)
    
