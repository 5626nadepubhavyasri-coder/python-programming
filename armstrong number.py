n = int(input("Enter a number: "))

temp = n
power = len(str(n))
total = 0

while n > 0:
    digit = n % 10
    total = total + digit ** power
    n = n // 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
