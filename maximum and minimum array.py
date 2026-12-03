numbers = [10, 5, 25, 3, 15]

largest = numbers[0]
smallest = numbers[0]

for number in numbers:

    if number > largest:
        largest = number

    if number < smallest:
        smallest = number

print("Largest element:", largest)
print("Smallest element:", smallest)
