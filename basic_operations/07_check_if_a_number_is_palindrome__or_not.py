# palindrome number/string is something which looks and sounds similar when it is reversed!!

n = 1234  # rev = 4321
num = n
reverse = 0


while num > 0:
    extractor = num % 10
    reverse = (reverse * 10) + extractor
    num = num // 10

if num == reverse:
    print("Palindrome ")

else:
    print("Not palindrome")


# time complexity of this --> O(log10(N)) .. where N is the Given Number
# space Complexity --> O(1) .. Constant
