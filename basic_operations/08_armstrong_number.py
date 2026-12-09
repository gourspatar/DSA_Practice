# Idea of armstrong number --> 153 -- sum of (every digit)**(number of digit)

n = 153
num = n
counter = 0
total = 0

while num > 0:
    counter += 1
    num //= 10

while num > 0:
    extractor = num % 10
    total = total + (extractor**counter)
    num = num // 10

if num == total:
    print("Armstong Number")
else:
    print("Not an Armmstrong Number")

# T.C = O(Log n) + O(Log n) ~ O(Log n)
# S.C = O(1)
