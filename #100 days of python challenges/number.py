number = int(input("Enter a number: "))
Divisor = int(input("Enter a divisor: "))
count = 0
for i in range(1, number + 1):
    count_factors = 0
    for j in range(1, i + 1):
        if i % j == 0:
            count_factors += 1
    if count_factors == Divisor:
        count += 1

print(count)
