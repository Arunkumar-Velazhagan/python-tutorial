month=int(input("Enter a month:"))
year=int((input("Enter a year:")))
if(month==2 and year%4==0):
    print("Number of 29 days")
elif(month==2):
    print("Number of 28 days")
elif(month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12):
    print("Number of 31 days")
else:
    print("Number of 30 days")