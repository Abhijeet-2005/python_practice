import random 

def numbers_game():
    choose = random.randint(0,100)
    guess_limit = 5 

    guesses_taken = 0
    while guesses_taken < guess_limit:
        userguess = int(input("what is your guess ? "))
        guesses_taken += 1
        if userguess == choose:
            print(f"correct!  your geuss {userguess}")
            break 
        if userguess < choose:
            print(f"{userguess} too low ")
        else:
            print(f"{userguess} too high ")
        if guess_limit== guesses_taken :
            print(f"no more guesses . the correct answer was {choose}")
numbers_game()
