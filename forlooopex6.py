a=[]
print("Enter five number:")
for i in range(5):
    num=int(input("Enter the number"+str(i+1)))
    a.append(num)
print(a)


sum=0
for i in a:
   sum=sum+i
print(sum)

for i in range(1,6):
    print(i*i*i)
