def prime(num):
    if num <= 1:  # Handling edge case
        print("Not a prime number")
        return
    
    flag = False  # Assume prime by default
    
    for i in range(2, num):  # Start from 2
        if num % i == 0:
            flag = True  # Found a divisor, not prime
            break  # Exit loop early
    
    if flag:  # If flag is True, it's not prime
        print("Not a prime number")
    else:
        print("Prime Number")

num = int(input("Enter a number: "))    
prime(num)
