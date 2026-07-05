def prime_numbers(n,i=2):
    if n==i:
        return True
    elif n%i==0:
        return False
    return prime_numbers(n,i+1)
n=int(input("Enter a number:"))
if prime_numbers(n):
    print("Yes,",n,"is Prime")
else:
    print("No,",n,"is not a Prime")
