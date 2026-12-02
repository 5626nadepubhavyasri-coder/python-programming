text = input("Enter a word: ").lower()
vowels = 0
consonants = 0

for letter in text:
    if letter in "aeiou":
        vowels += 1
    elif letter.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
