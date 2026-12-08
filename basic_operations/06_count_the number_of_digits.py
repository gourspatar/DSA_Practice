n = 982365
num = n
counter = 0

while num > 0:
    counter += 1
    num = num // 10

print(counter)

# T.C = O(Log10(N))
# S.C = O(1)

# Another way .. using python buid in Math library

from math import *


def countDigits(n):
    return int(log10(n) + 1)


print(countDigits(98532))


# when you do log10 of a number then add 1 .. you will always get the count of that nummber !!


# T.C = O(1)
# S.C = O(1)
