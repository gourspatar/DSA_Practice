# Recursion using parameters
# print x n times ... suppose i want to prinnt 17 - 3 times


def func(x, n):
    if n == 0:
        return
    print(x)

    func(x, n - 1)


# func(17, 3)

# Print 1 - N using recursion


def func(x, n):
    if x > n:
        return

    print(x)
    func(x + 1, n)


# func(1, 5)

# Now Do N to 1 using Tail Recursion !!!


def func(x, n):
    if x > n:
        return

    func(x + 1, n)
    print(x)


# func(1, 10)

# N to 1 using head recursion


def func(x, n):
    if x < 1:
        return

    print(x)
    func(x - 1, n)


# func(10, 1)

# same thing another format


def func(n):
    if n == 0:
        return
    print(n)

    func(n - 1)


# func(10)

# 1 to n Using Tail


def func(x, n):
    if x < n:
        return

    func(x - 1, n)
    print(x)


func(5, 1)

# 5,1
# 4,1
# 3,1
# 2,1
# 1,1
