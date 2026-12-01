import art
import random

# def random_card(list_from_which_append):
#     return random.choice(list_from_which_append)
# def two_player_deal(list_from_which_append,player_1,player_2):
#     player_1.append(random_card(list_from_which_append))
#     player_1.append(random_card(list_from_which_append))
#     player_2.append(random_card(list_from_which_append))
#     player_2.append(random_card(list_from_which_append))
# def play_game():
#     print(art.logo)
#     cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
#     want_to_continue="y"
#     player_1 = []
#     player_2 = []
#     two_player_deal(cards,player_1,player_2)
#     score_1=player_1[0]+player_1[1]
#     score_2=player_2[0]+player_2[1]
#     print(f"Your cards: {player_1}, current score: {score_1}"
#           f"\nComputer' s first card: {player_2[0]}")
#     get_another=input("Do you want to pick another card? (y/n): ").lower()
#     while get_another != "y" and get_another != "n":
#         get_another=input("Do you want to pick another card? (y/n): ").lower()
#     if get_another == "y":
#         player_1.append(random_card(cards))
#         score_1+=player_1[2]
#     if score_1>21:
#         print("You lose - more than 21 points!")
#     elif score_1>score_2:
#         print("You win!")
#     else:
#         print("You lose - less points than oponent!")
#     print(f"Your cards: {player_1}, current score: {score_1}")
#     print(f"Computer cards: {player_2} and score: {score_2}")
#     want_to_continue=input("\nDo you want to continue? (y/n): ").lower()
#     while want_to_continue != "y" and want_to_continue != "n":
#         want_to_continue=input("Do you want to continue? (y/n): ").lower()
#     if  want_to_continue == "y":
#         play_game()
# play_game()
def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return int(random.choice(cards))
def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    elif 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def play_game():
    user_cards = []
    computer_cards = []
    winner=""
    continued_or_not = "y"
    while continued_or_not == "y":
        for _ in range(2):
            user_cards.append(deal_card())
            computer_cards.append(deal_card())
        print("Your cards: ", user_cards)
        print("Computer first card: ", computer_cards[0])
        want_card=input("\nDo you want to draw? (y/n): ").lower()
        while want_card != "y" and want_card != "n":
            want_card = input("\nDo you want to draw? (y/n): ")
        if want_card == "y":
            user_cards.append(deal_card())
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        if user_score > 21:
            winner = "computer"
        elif user_score == 0:
            winner = "Blackjack !! you won"
        elif computer_score == 0:
            winner = "Blackjack !! computer won"
        elif computer_score > user_score:
            winner = "computer"
        elif computer_score == user_score:
            winner = "draw"
        else:
            winner = "user"
        print("The winner is: ", winner)
        print("Your score: ", user_score)
        print("Computer score: ", computer_score)
        print(user_cards, computer_cards)
        continued_or_not = input("\nWant to continue? any key to continue (y/n): ")
        user_cards.clear()
        computer_cards.clear()
play_game()