import random
import art
import game_data
#Czyszczenie wynikow
def clear():
    print("\n" * 100)
#Wylosowanie randomowej liczby
def random_number_from_list(lista):
    random_number = random.randint(1,len(lista))
    return random_number
def compare(follower_count_1,follower_count_2):
    if follower_count_1>follower_count_2:
        return "A"
    else:
        return "B"
def play_game():
    score = 0
    random_number_1 = random_number_from_list(game_data.data)
    name_1 = game_data.data[random_number_1]["name"]
    description_1 = game_data.data[random_number_1]["description"]
    country_1 = game_data.data[random_number_1]["country"]
    follower_count_1 = game_data.data[random_number_1]["follower_count"]
    while True:
        print(art.logo)
        random_number_2 = random_number_from_list(game_data.data)
    # Wyciagniecie na podstawie liczby z zakresu rozmiaru listy elementu "name"
        name_2 = game_data.data[random_number_2]["name"]
        description_2= game_data.data[random_number_2]["description"]
        country_2= game_data.data[random_number_2]["country"]
        follower_count_2 = game_data.data[random_number_2]["follower_count"]
        print(f"Compare A: {name_1}, {description_1}, from {country_1}\n"+
              art.vs+
              f"\nCompare B: {name_2}, {description_2}, from {country_2}")
        guess = input(f"Your score is {score} Choose an option (A or B): ").capitalize()
        while guess != "A" and guess != "B":
            guess = input(f"Your score is {score} Choose an option (A or B): ").capitalize()
        result = compare(follower_count_1,follower_count_2)
        if str(result) == str(guess):
            score += 1
            if result == "B":
                random_number_1 = random_number_2
                name_1 = name_2
                description_1 = description_2
                country_1 = country_2
                follower_count_1 = follower_count_2
            print(f"You guessed {guess} You are correct! Your score is {score}.")
        else:
            print(f"You guessed {guess} You are wrong! You end with score {score}.")
            return
        next = input("Next one (Enter)")
        clear()
play_game()