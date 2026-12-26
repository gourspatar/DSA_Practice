# insertion sort

nums = [3, 5, 6, 4, 8, 9, 10, 7, 1]


def func(nums):

    for i in range(1, len(nums)):

        key = nums[i]
        j = i - 1

        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1

        nums[j + 1] = key

    return nums


print(func(nums))

# T.C = O(N**2) -- sum of n natural number
# S.C = O(1)
