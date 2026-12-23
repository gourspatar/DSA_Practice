# Find the fibonacci Number USing Recursion

# sample -- addtion of concecutive 2 numbers will give you the 3rd number

# 0 1 1 2 3 5 8 13 --> addition of 0 + 1 = 1

arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def func(n):
    if n <= 1:
        return n

    return func(n - 1) + func(n - 2)


print(func(10))

# T.C = O(2**n)
# S.C = O(2**n)
