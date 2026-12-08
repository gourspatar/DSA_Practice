# extraction of digits from loops

#  lets say number is n = 6769

n = 6769
num = n

while num > 0:
    last_digit = num % 10  # 9 will be extracted initially
    print(last_digit)
    num = num // 10
