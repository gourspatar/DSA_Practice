# Reverse an array using recursion but of given length
# like the desired reverse length will be given

num = [3, 4, 7, 9, 2]
# L = 1 to R = 3 .. rev 4 to 9


def func(num, l, r):
    if l >= r:
        return
    else:
        num[l], num[r] = num[r], num[l]

    # num[l], num[r] = num[r], num[l]
    func(num, l + 1, r - 1)


func(num, 0, 4)
print(num)

# T.C = O(N/2) ~ O(N)
# S.C = O(K/2) ~ O(K) .. where K is the Stack Space
