hexa_decimal = input()[::-1]
decimal = 0
l = 0

for i in hexa_decimal:
    if i.isdigit():
        decimal += int(i) * (16 ** l)
    elif i == 'A':
        decimal += 10 * (16 ** l)
    elif i == 'B':
        decimal += 11 * (16 ** l)
    elif i == 'C':
        decimal += 12 * (16 ** l)
    elif i == 'D':
        decimal += 13 * (16 ** l)
    elif i == 'E':
        decimal += 14 * (16 ** l)
    elif i == 'F':
        decimal += 15 * (16 ** l)
    l += 1 
print(decimal)


