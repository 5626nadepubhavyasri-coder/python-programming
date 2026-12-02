a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = a
y = b

while b != 0:
    a, b = b, a % b

gcd = abs(a)

if x == 0 and y == 0:
    print("LCM is undefined")

else:
    lcm = abs(x * y) // gcd

    print("GCD:", gcd)
    print("LCM:", lcm)
