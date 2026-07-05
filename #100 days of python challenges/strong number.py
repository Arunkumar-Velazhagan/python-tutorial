def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

num = int(input("Enter a number: "))
sum = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum += factorial(digit)
    temp //= 10

if sum == num:
    print("It is a strong number")
else:
    print("It is not a strong number")










