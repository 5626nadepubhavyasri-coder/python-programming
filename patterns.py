n = int(input("Enter number of rows: "))

print("Pattern 1:")

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

print("Pattern 2:")

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

print("Pattern 3:")

for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)
