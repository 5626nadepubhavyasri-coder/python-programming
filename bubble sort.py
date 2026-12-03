numbers = [5, 2, 8, 1, 3]

n = len(numbers)

for i in range(n):
    for j in range(n - 1 - i):

        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = (
                numbers[j + 1], numbers[j]
            )

print("Sorted list:", numbers)
