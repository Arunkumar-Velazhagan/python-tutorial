from functools import reduce

nums = [1, 2, 3, 4]

# reduce works as follows:
# Step 1: a=1, b=2 → a+b=3
# Step 2: a=3, b=3 → a+b=6
# Step 3: a=6, b=4 → a+b=10

total = reduce(lambda a, b: a + b, nums)

print(total)  # Output: 10
#python -c "from functools import reduce; print(reduce(lambda a, b: a + b, [1,2,3,4]))"
