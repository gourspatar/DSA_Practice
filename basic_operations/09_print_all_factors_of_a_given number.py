#  print all factors of a given number .. !!
# for ex: 10 --> [1 , 2 , 5 , 10]
# 7 --> [1 , 7]

# Brute Force
n = 10
num = n
result = []

for i in range(1, num + 1):
    if num % i == 0:
        result.append(i)

print(result)

# T.C = O(n + 1) ~ O(n)
# S.C = O(k) .. where k will be the total number of factors

# -----------------------------------------------------------------------------------------------


# Better Solution
# ex:  10 --> [1 , 2 , 5 , 10]
# every number's factors are within its half limit and then the number itself

n = 100
num = n
result = []

for i in range(1, (num // 2) + 1):
    if num % i == 0:
        result.append(i)

result.append(num)
print(result)

# T.C = O(n/2+1) ~ O(n)
# S.C = O(k) .. where k is the total num of factors
