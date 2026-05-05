# 1) Define the function
def palind(r):
    # 2) Initialize pointers
    e = len(r) - 1
    s = 0

    # 3) Compare elements from both ends
    while s < e:
        if r[s] != r[e]:
            return False
        s += 1
        e -= 1

    # 4) If no mismatch
    return True


# 5) Create the tuple
r = (1, 2, 3, 3, 2, 1)

# 6) Call the function and print result
if palind(r):
    print("The Tuple is Flip-Flop")
else:
    print("The Tuple is not Flip-Flop")