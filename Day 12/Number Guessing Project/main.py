from art import logo
import random

def compare_guess(real_num, attempts):
    guess = int(input("Make a guess:\n"))
    correct = False
    if guess > real_num:
        print("Too high")
    elif guess < real_num:
        print("Too low")
    else:
        print("That's correct!")
        correct = True
    return correct

def play_game():
    print("\n" * 20)
    print(logo)
    number = random.randint(1, 100)
    print("I am thinking of a number between 1 and 100.")
    difficulty_attempts = {"easy": 10, "hard": 5}
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard' ")
    attempts = difficulty_attempts[difficulty]
    correct_guess = False
    while not correct_guess:
        if attempts == 0:
            print(f"You are out of attempts. The correct number was {number}")
            break
        print(f"You have {attempts} attempts remaining to guess the number")
        correct_guess = compare_guess(number, attempts)
        attempts -= 1

play_game()