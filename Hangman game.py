import random

numGuesses = 5

print("Welcome to my hangman program")
print("You only have 5 guess  ")
wordlist = ["banana", "chair", "car", "house", "fruit", "phone"]

chosen_word = random.choice(wordlist)
display_word = []
for letter in  chosen_word:
    display_word += "_"
print(display_word)

game_over = False

while not game_over:
        numGuesses -= 1
        guess = input("Guess a letter ").lower()
        for position in range(len(chosen_word)):
            letter = chosen_word[position]
            if  letter == guess:
                 display_word[position] = letter
        print(display_word)

        if "_" not in display_word:
            print("You win")
            game_over = True

        if numGuesses == 0 :
            game_over = True
            print("\n  You ran out of guesses. ")
