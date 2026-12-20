# Two Types Of Recursion ..
#  Head Recursion -->

# c = 0


# def namecall():
#     global c

#     if c == 4:
#         return

#     print("Gour")
#     c += 1

#     namecall()


# namecall()

# Tail Recursion ->

c = 0


def namecall2():
    global c

    if c == 4:
        return
    c += 1
    namecall2()

    print("Gour S. Patar")


namecall2()
