questions = [
    {
        "question": "Which language is used for AI?",
        "options": ["A. Python", "B. HTML", "C. CSS"],
        "answer": "A"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "A. Computer Power Unit",
            "B. Central Processing Unit",
            "C. Central Program Unit"
        ],
        "answer": "B"
    },
    {
        "question": "Which data structure uses key-value pairs?",
        "options": ["A. List", "B. Tuple", "C. Dictionary"],
        "answer": "C"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer: ").upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\nFinal Score:", score, "/", len(questions))

percentage = score / len(questions) * 100

print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent!")
elif percentage >= 50:
    print("Good job!")
else:
    print("Keep practicing!")
