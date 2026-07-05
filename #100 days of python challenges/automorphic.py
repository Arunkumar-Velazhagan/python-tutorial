num=int(input("Enter a number:"))
sqrnum=num*num
temp=len(str(num))
lastdigit=int(str(sqrnum) [-temp:])
if lastdigit==num:
    print("Automorphic Number")
else:
    print("Not an Automorphic Number")