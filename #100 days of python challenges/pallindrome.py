num = int(input("Enter a number:"))
flag = num
reverse = 0
while flag > 0:
    remainder = flag % 10
    reverse = (reverse * 10) + remainder
    flag = flag // 10
if num == reverse:
  print('Palindrome')
else:
  print("Not Palindrome")




