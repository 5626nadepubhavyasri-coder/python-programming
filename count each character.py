text = input("Enter a word: ")

for letter in text:
    if text.index(letter) == text.find(letter):
        print(letter, ":", text.count(letter))
