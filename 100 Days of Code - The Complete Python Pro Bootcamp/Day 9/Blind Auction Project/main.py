import art
print(art.logo)
print("Welcome to the secret auction program")
# TODO-1: Ask the user for input
bidding_dictionary = {}
czy_gramy_dalej=True
while czy_gramy_dalej == True:
    user_name= input("Please enter your name: ")
    user_price=input("Please enter your price: ")
# TODO-2: Save data into dictionary {name: price}
    bidding_dictionary[user_name] = user_price
# TODO-3: Whether if new bids need to be added
    check = input("Are there any other bidders? Type 'yes' or 'no'\n")
    while check != "yes" and check != "no":
        check = input("Please enter 'yes' or 'no'\n")
    if check == "no":
        czy_gramy_dalej = False
    print("\n"*100)
# TODO-4: Compare bids in dictionary
def find_winner(bidding_dictionary):
    winner = ""
    winner_bid = 0
    for user in bidding_dictionary:
        if winner_bid<int(bidding_dictionary[user]):
            winner=str(user)
            winner_bid=int(bidding_dictionary[user])
    print(f"{winner} is the winner with a bid of ${winner_bid}")
def find_winners2(bidding_dictionary):
    winner = max(bidding_dictionary, key=bidding_dictionary.get)
    print(f"{winner} is the winner with a bid of ${bidding_dictionary[winner]}")
find_winners2(bidding_dictionary)
