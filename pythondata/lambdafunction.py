#lambda function
#lambda argument:expression
#use adding 
add=lambda a,b:a+b
print(add(1,2))

#use square
square=lambda a,b:a*b
print(square(2,2,))

#using another method
square=lambda a: a*a
print(square(4))

#map in lambda function:
fruits=["apple","orange","pineapple","guava"]
result=list(map(lambda fruit: fruit.upper(),fruits))
print(result)

#even number using filter :
numbers=[1,2,3,4,5,6,7,8,9,10]
result=list(filter(lambda x:x%2==0,numbers))
print(result)

#odd number using filter;
numbers=[1,2,3,4,5,6,7,8,9,10]
result=list(filter(lambda x:x%2==1,numbers))
print(result)

#reduce in lambda function
from functools import reduce

nums = [1, 2, 3, 4]

# reduce works as follows:
# Step 1: a=1, b=2 → a+b=3
# Step 2: a=3, b=3 → a+b=6
# Step 3: a=6, b=4 → a+b=10

total = reduce(lambda a, b: a + b, nums)

print(total)  # Output: 10
#python -c "from functools import reduce; print(reduce(lambda a, b: a + b, [1,2,3,4]))"
