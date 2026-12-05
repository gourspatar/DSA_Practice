# Bubble Sort !!

array = [5, 3, 8, 2, 1]

n = len(array)
for i in range(n):
    for j in range(n - i - 1):
        if array[j] > array[j + 1]:
            array[j + 1], array[j] = array[j], array[j + 1]  # Then Swap

print(array)


#  one -1 is for to avoid out of bound .. and -i is to avoid traversing of already sorted elements !!
