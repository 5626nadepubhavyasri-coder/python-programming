text = input("Enter a word: ")
result = ""

for letter in text:
    if letter not in result:
        result = result + letter

print(result)
