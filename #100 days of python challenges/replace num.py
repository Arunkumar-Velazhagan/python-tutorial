def replace_num(n):
    return int(str(n).replace("0", "1"))

num = int(input("Enter a number: "))
result = replace_num(num)  
print(result)  

