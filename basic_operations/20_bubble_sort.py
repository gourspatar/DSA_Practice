# Bubble sort
nums = [5, 8, 1, 6, 9, 2, 4]
# nums = [1, 2, 3, 4]


def func(nums):
    for i in range(0, len(nums) - 1):
        swapped = False

        for j in range(0, len(nums) - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True

        if swapped == False:
            break

    return nums


print(func(nums))

# T.C = O(n(n+1)/2) ~ O(N**2) avg case
# S.C = O(1)
