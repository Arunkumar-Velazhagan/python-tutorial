def occurancedigit(number,digit):
    count=0
    while number>0:
        if(number%10==digit):
            count=count+1
        number=number//10
    return count
number=828282
digit=2
print(f" The Occurrence of a Digit in a given Number is:",occurancedigit(number,digit))
 