num=int(input("Enter a number:"))
num1=str(num)
sum=0
for i in num1:
    sum=sum+int(i)
if(num%sum==0):
        print(num,"Harshad Number")
else:
    print(num,"Not Harshad Number")