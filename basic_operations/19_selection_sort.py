# Selection Sort
nums = [1, 7, 8, 4, 5, 6, 9, 2]


def func(nums):
    for i in range(0, len(nums)):
        min_index = i

        for j in range(i + 1, len(nums)):
            if nums[j] < nums[min_index]:
                min_index = j

        nums[i], nums[min_index] = nums[min_index], nums[i]
    return nums


print(func(nums))
