a = input("Enter a number (or x): ")

if a.lower() == "x":
    i = 1
    while True:   # infinite odd numbers
        print(i, end=", ")
        i += 2
else:
    a = int(a)
    if a % 2 == 0:   # if even
        limit = a - 1
    else:            # if odd
        limit = a

    for i in range(1, 2*limit, 2):
        if i == 2*limit - 1:
            print(i, end="")
        else:
            print(i, end=", ")
