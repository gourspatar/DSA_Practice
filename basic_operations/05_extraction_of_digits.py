# extraction of digits from loops

#  lets say number is n = 6769

n = 6769
num = n

while num > 0:
    last_digit = num % 10  # 9 will be extracted initially
    print(last_digit)
    num = num // 10


# Time Complexity = O(Log10(N)) .. Where N is the number Given .. when a number is repeatedly divided by 10
# .. it's time Complexity will always be = O(Log10(N))

#  space Complexity = O(1)  .. Const
