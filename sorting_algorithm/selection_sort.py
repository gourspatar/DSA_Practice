# pseudocode logic

# FOR i from 0 to n-2

#     Assume the first unsorted number is smallest

#     FOR j from i+1 to n-1

#         IF current number is smaller than smallest number

#             Remember the new smallest position

#     Swap the smallest number with position i


array = [5, 3, 8, 1, 4]

n = len(array)

for i in range(n - 1):

    min_index = i

    for j in range(i + 1, n):

        if array[j] < array[min_index]:
            min_index = j

    array[i], array[min_index] = array[min_index], array[i]

print(array)
