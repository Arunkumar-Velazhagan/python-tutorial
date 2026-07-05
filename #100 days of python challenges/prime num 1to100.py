primes = []
for num in range(1, 101):
    is_prime = True  
    for i in range(2, num):
        if num % i == 0: 
            is_prime = False
            break
    if is_prime and num > 1:
        primes.append(num)
print("The prime numbers between 1 and 100:", primes)
