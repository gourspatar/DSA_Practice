# Pre-storing values into some data structure like -- {List,Dict,Set} and then fetching it !!

# n = [5,3,2,2,1,5,5,7,5,10]
# m = [10,111,1,9,5,67,2]
# our test -- count the frequency of m appears in n

# Brute Force Way!!

n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]

count = 0

for i in m:
    for j in n:
        if i == j:
            count += 1

print(count)

# T.C = O(m*n)
# S.C = O(1)

# ------------------ Optimal Solution
# pre-storing values  technique

n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]
total = 0

hash_list = [0] * 11  # -- [number you want] * desired length
for i in n:
    hash_list[i] += 1

# what did is pre-storing values .. so that i can use it later

for j in m:
    if j <= 0 or j > 10:
        pass
        # print(0)
    else:
        total += hash_list[j]
        # print(hash_list[j])

# If you want total count .. you can simply add them like the previous

print(total)

# T.C = O(n+m) ~ O(2*N) ~ O(N)
# S.C = O(11) ~ O(1) -- Constant

# -------------- Using Dictionary ---------------
n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]

freq_map = {}
total = 0

for i in range(0, len(n)):  # this is for storing the freq in freq map
    if n[i] in freq_map:
        freq_map[n[i]] += 1
    else:
        freq_map[n[i]] = 1

for i in range(0, len(m)):  # and this is for fetching the freq from freq map
    if i in freq_map:
        total += freq_map[i]
        # print(freq_map[i])

print(total)
