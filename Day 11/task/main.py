import random
from art import logo

while True:
    play = input("Do you want to play a game of Blackjack? (y/n)\n")
    if play == "n":
        break
    print("\n" * 20)
    print(logo)
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    dealer_hand = [random.choice(cards), random.choice(cards)]
    player_hand = [random.choice(cards), random.choice(cards)]
    score = sum(player_hand)
    if score == 21:
        print(f"You have blackjack. You win.")
        continue
    if sum(dealer_hand) == 21:
        print(f"The computer has Blackjack. You lose.")
        continue
    while True:
        print(f"Your cards: {player_hand}, current score: {score}")
        print(f"Computer's first card: {dealer_hand[0]}")
        hit = input("Type 'y' to get another card, type 'n' to pass\n")
        if hit == "y":
            card = random.choice(cards)
            if card == 11:
                if score + card > 21:
                    card = 1
            player_hand.append(card)
            score = sum(player_hand)
            if score > 21:
                break
        else:
            break
    if score > 21:
        print(f"Your final hand: {player_hand}, final score: {score}")
        print(f"Computer's final hand: {dealer_hand}, final score: {sum(dealer_hand)}")
        print("You went over 21. You lose.")
        continue
    while sum(dealer_hand) < 16:
        card = random.choice(cards)
        if card == 11:
            if sum(dealer_hand) + card > 21:
                card = 1
        dealer_hand.append(card)
    print(f"Your final hand: {player_hand}, final score: {score}")
    print(f"Computer's final hand: {dealer_hand}, final score: {sum(dealer_hand)}")
    if sum(dealer_hand) > 21:
        print("Computer went over 21. You win!.")
    elif sum(dealer_hand) > score:
        print("You lose")
    elif score == sum(dealer_hand):
        print("It's a tie!")
    else:
        print("You win!")






