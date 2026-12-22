# check if a string is palindrome or not using recursion !!

# Sample --> MOM -- True
#  Gour -- False

string = "GOUR"


def func(string, l, r):
    if l >= r:
        print("True")
        return

    if string[l] != string[r]:
        print("False")
        return

    func(string, l + 1, r - 1)


func(string, 0, len(string) - 1)

#  Same Thing Using ------ for Loop

string = "anbcddcbna"


for i in range(0, len(string) // 2):

    if string[i] != string[((len(string)) - 1) - i]:
        print("It's Not a Palindrome")
        break

else:
    print("It's a Palindrome")

# -------------------- Using While loop !!

string = "NITIN"
length = len(string)
left = 0
right = length - 1

while left < right:
    if string[left] != string[right]:
        print("False")
        break

    left += 1
    right -= 1

else:
    print("True")
