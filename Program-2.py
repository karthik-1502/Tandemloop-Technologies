a = input("Enter a number (or x): ")

if a == "x":
    i = 1
    while True:
        print(i, end=", ")
        i += 2
else:
    a = int(a)
    for i in range(1, 2*a, 2):
        print(i, end=" ")
