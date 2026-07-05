def isprime(n):
    if n<2:
        return False
    for i in range(2,n+1):
        if n%i==0:
            return False
        return True
def sum_of_two_primes(n):
    for i in range(2,n):
        if isprime(i) and isprime(n-i):
            return True,(i,n-i)
        return False,()
num=int(input("Enter a number:"))
can_be_expressed,primes=sum_of_two_primes(num)
if can_be_expressed:
    print(f"{num} can be expressed as the sum of two primes: {primes[0]} + {primes[1]}")
else:
    print(f"{num} cannot be expressed as the sum of two prime numbers")
          
          
