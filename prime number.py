n = int(input("Enter a number: "))

count = 0

if n > 1:
    for i in range(1, n + 1):
        if n % i == 0:
            count = count + 1

    if count == 2:
        print("Prime Number")
    else:
        print("Not a Prime Number")

else:
    print("Not a Prime Number")
