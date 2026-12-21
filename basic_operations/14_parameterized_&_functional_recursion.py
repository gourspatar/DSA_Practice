# Parameterized Recursion
# Sum of 1 - N using Parameterized Recursion


def func(sum, x, n):
    if x > n:
        print(sum)
        return

    func(sum + x, x + 1, n)


func(0, 1, 4)

# Fumctional Recursion

# 1 - N sum using Fumctional Recursion
# Rule To keep in mind --
# 1)To create a flow
# 2)Create a base condition


def func(N):
    if N == 1:
        return 1

    return N + func(N - 1)


func(4)


# 4 + f(3)
# 3 + f(2)
# 2 + f(1)

# T.C = O(N)
# S.C = O(N) N = Stack Space
