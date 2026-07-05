decimal=36
num=decimal
octal=""
while decimal:
    rem=decimal%8
    octal=str(rem)+octal
    decimal=decimal//8
print("The decimal number is {}\nThe octal number is {}".format(num,octal))