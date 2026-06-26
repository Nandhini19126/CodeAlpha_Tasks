import random
def hangman():
    words = ["python", "student", "program", "person", "project"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("===== Hangman Game ===c==")
    while attempts > 0:
        #Display the word
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_"

        print("\nWord: ", display)

        #Check for Win
        if "_" not in display:
            print("Congratulations! You Won!")
            break
        guess = input("Enter a letter: ").lower()
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)
        if guess in word:
            print("Correct Guess!")
        else:
            attempts -= 1
            print("Wrong Guess!")
            print("Attempts Left: ", attempts)

    if attempts == 0:
        print("Game Over! You Lost!")
        print("The word was: ", word)

#Function call
hangman()