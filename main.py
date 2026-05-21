import random


words = ["python", "tata", "tesla", "delhi", "apple"]


word = random.choice(words)


display = ["_"] * len(word)

chances = 6
guessed_letters = []

print("Welcome to Hangman Game!")
print("Word:", " ".join(display))

while chances > 0 and "_" in display:
    guess = input("\nEnter a letter: ").lower()

 
    if len(guess) != 1 or not guess.isalpha():
        print("Enter a valid single letter")
        continue

    if guess in guessed_letters:
        print("Already guessed")
        continue

    guessed_letters.append(guess)


    if guess in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess


    else:
        chances -= 1
        print("Wrong! Chances left:", chances)

    print("Word:", " ".join(display))
    print("Guessed letters:", guessed_letters)


if "_" not in display:
    print("\nYou Won!")
else:
    print("\nYou Lost!")

print("Word was:", word)
