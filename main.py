import random

def guessy_game(x):
    randomNumber = random.randint(1, x)
    guessy_game = 0
    while guessy_game != randomNumber:
        guessy_game = int(input(f"Guess the number between 1 and {x}: "))
        if guessy_game < randomNumber:
            print("Number too low. Guess Again")
        elif guessy_game > randomNumber:
            print("NUmber too high, guess again")
    print(f"Congo! You guessed it right {randomNumber}")
guessy_game(15)
