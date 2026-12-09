# there are two methods to store frequency in dictionary

# Method - 1

# demo --> nums = [5,6,7,7,1,9,111,1,1,5,1,1]

nums = [5, 6, 7, 7, 1, 9, 111, 1, 1, 5, 1, 1]

freq_map = {}  # or freq_map = dict()
for i in range(0, len(nums)):
    if nums[i] in freq_map:
        freq_map[nums[i]] += 1
    else:
        freq_map[nums[i]] = 1

# now if  someone wants to acess the frequency .. they can easily do so
# print(freq_map[x])     --> where x is the key whose freq you want to know

# T.C = O(N) .. for iterating through the numbers .. otherwise accessing and updating is O(1)
# S.C = O(N) .. for worst case

# ---------------------------------------------------------------
# Method 2


nums = [5, 6, 7, 7, 1, 9, 111, 1, 1, 5, 1, 1]

hash_map = {}
n = len(nums)

for i in range(0, n):
    hash_map[nums[i]] = hash_map.get(nums[i], 0) + 1

# .get(value(if exists), fall back value)

# T.C = O(N)
# S.C = O(N) --> worst case
