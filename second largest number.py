numbers = [12, 45, 7, 89, 23]
numbers = list(set(numbers))
numbers.sort()

if len(numbers) >= 2:
    print("Second largest:", numbers[-2])
else:
    print("No second largest number")
