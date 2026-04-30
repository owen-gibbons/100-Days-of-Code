from random import choice
from art import logo
from art import vs
from game_data import data

GUESS_MAPPING = {"a": True, "b": False,}

def compare_guess(person1, person2):
    if data.get(person1).follower_count > data.get(person2).follower_count:
        return True
    else:
        return not False
def game_logic(first_person, score):
    second_person = choice(data)
    while second_person == first_person:
        second_person = choice(data)
        data.remove(second_person)
    print(f"Compare A: {first_person["name"]}, a {first_person["description"]}, from {first_person["country"]}.")
    print(vs)
    print(f"Against B: {second_person["name"]}, a {second_person["description"]}, from {second_person["country"]}.")
    guess = input("Who has more followers? Type 'A' or 'B': ").lower()
    correct = GUESS_MAPPING[guess] == (first_person["follower_count"] > second_person["follower_count"])
    if correct:
        score += 1
        print(f"You're right! Current score: {score}")
        if GUESS_MAPPING[guess]:
            game_logic(first_person, score)
        else:
            game_logic(second_person, score)
        return 0
    else:
        print(f"Sorry, that's wrong. Final score: {score}")
        return 0



def play_game():
    print("\n" * 20)
    print(logo)
    initial_person = choice(data)
    data.remove(initial_person)
    game_logic(initial_person, 0)

play_game()