#Python quiz game
questions = ("How many planets are there in the solar system?: ",
            "What is the biggest country in size?: ",
            "Who is Pingu?"
            )

options = ( ("A. 10", "B. 8", "C. 12", "D. 5"),
            ("A. Brazil", "B. USA", "C. China", "D. Russia"),
            ("A. Penguin", "B. Fish", "C. Cat", "D. Shark") )

answers = ("B", "D", "A")

guesses = []
score = 0
question_num = 0

for question in questions:
    print("----------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score  += 1
        print("CORRECT")
    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer.")
    question_num += 1

print("----------------------------")
print("          RESULTS           ")
print("----------------------------")
print("answers: ", end=" ")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end=" ")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score/len(questions) * 100) # to get percentage
print(f"Your score is {score}%")