# Two Types Of Recursion ..
#  Head Recursion --> you do the task befoce calling the function

# c = 0


# def namecall():
#     global c

#     if c == 4:
#         return

#     print("Gour")
#     c += 1

#     namecall()


# namecall()

# Tail Recursion -> you call the function first the do the task (can be printing something)

c = 0


def namecall2():
    global c

    if c == 4:
        return
    c += 1
    namecall2()

    print("Gour S. Patar")


namecall2()
