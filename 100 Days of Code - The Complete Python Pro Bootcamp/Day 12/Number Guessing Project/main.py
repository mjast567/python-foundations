import art
from random import randint
def random_number():
    number = randint(1, 100)
    return number
def check_difficulty(difficulty):
    difficulties = {
        "easy" : 10,
        "medium" : 8,
        "hard" : 5,
    }
    while difficulty not in difficulties:
        difficulty = input("Wrong difficulty, please choose correct difficulty. Type 'easy' 'medium' 'hard' to play a game: ")
    return difficulties[difficulty]
def compare_numbers(computer_number, user_number):
    if computer_number > user_number:
        print("Too low")
        return False
    elif computer_number < user_number:
        print("Too high")
        return False
    else:
        print("Correct. You got it!")
        return True
def play_game():
    print (art.logo)
    still_playing = "True"
    while still_playing == "True":
        difficulty = input("Welcome to Number Guessing Project\n"
                           "I'm thinking of a number between 1 and 100\n"
                           "Type 'easy' or 'medium' to play a game.\n"
                           "Please choose a difficulty. Type 'easy' 'medium' 'hard': ")
        lives = int(check_difficulty(difficulty))
        number = random_number()
        guess = 0
        print (f"number of lives: {lives} and number: {number}")
        user_guess = int(input("Guess a number between 1 and 100: "))
        while lives > 0:
            check = compare_numbers(number, user_guess)
            if check:
                break
            user_guess = int(input("Guess a number between 1 and 100: "))
            lives -= 1
            if lives == 0:
                print ("You lost!")
        still_playing = (input("Do you want to play again (True/False): ").capitalize())
        while still_playing not in ["True", "False"]:
            still_playing = (input("Do you want to play again (True/False): ").capitalize())
play_game()