import math
def permutation(n,r):
    if r>n:
        return 0
    return math.factorial(n)
n=int(input("Enter a number of people (n):"))
r=int(input("Enter a number seat (r):"))
result=permutation(n,r)
ways=str(result) [:5]
print(f"The number of ways to seat {n} people in {r} seats is: {ways}")
