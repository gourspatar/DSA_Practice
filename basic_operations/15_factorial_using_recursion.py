# Factorial of a number using recursion

# example -- 6! = 6 * 5 * 4 * 3 * 2 * 1 = 720
# Parameterized recursion !!


def func(fact, n):
    if n < 1:
        print(fact)
        return

    fact *= n
    func(fact, n - 1)


# func(1, 6)

# Functional Recursion

# 1) create a flow
# 2) Base Case


def func(n):
    if n == 0 or n == 1:
        return 1

    return n * func(n - 1)


print(func(6))


# T.C = O(N)
# S.C = O(K) .. where K is the Stack Space
