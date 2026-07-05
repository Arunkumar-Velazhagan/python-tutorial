num=int(input("Enter a number:"))
factor=[]
for i in range(1,num+1):
    if i==1:
        continue
    if num%i==0:
        flag=0
        for j in range(2,i):
            if i%j==0:
                flag=1
                break
        if flag==0:
            factor.append(i) 
            print(factor)  

