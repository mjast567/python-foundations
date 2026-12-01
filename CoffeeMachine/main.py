# TODO: 2 Check if resources are sufficient to make drink order
import resource
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
price_list = {
    "espresso": 1.5,
    "latte": 2.5,
    "cappuccino": 3.0,
}
coins = {
    "penny" : 0.01,
    "nickel" : 0.05,
    "dime" : 0.10,
    "quarter" : 0.25,
}
def calculate_value (pennies, nickles, dimes, quarters):
    value = (coins["penny"] * pennies) + (coins["nickel"] * nickles) + (coins["dime"] * dimes) + (coins["quarter"] * quarters)
    return value
def buy (coffe_type,price_list,money_in_dollars):
    if price_list[coffe_type] > money_in_dollars:
        print(f"Sorry, you don't have enough money for {coffe_type}. It costs {price_list[coffe_type]}.")
        return 0
    else:
        return 1
def brew (coffee_type, resource):
    ingredients = MENU[coffee_type]["ingredients"]
    for item in ingredients:
        if ingredients[item] > resource[item]:
            print(f"Sorry, you don t have enough {item}")
            return 0
        resource[item] -= ingredients[item]
    return 1
# TODO: 1 Print coffee machine resources
coffee_machine_on = True
while coffee_machine_on == True:
    user_input = input("What would you like? (espresso, latte, cappuccino): ").lower()
    if user_input not in MENU:
        if user_input == "off":
            coffee_machine_on = False
        elif user_input == "report":
            for item in resources:
                print(f"{item.capitalize()}: {resources[item]}")
        else:
            print("Invalid Choice")
        continue
    penny = int(input("How many pennies you have: "))
    nickel = int(input("How many nickles you have: "))
    dime = int(input("How many dimes you have: "))
    quarter = int(input("How many quarters you have: "))
    money = calculate_value (penny, nickel, dime, quarter)
    paying = buy(user_input, price_list, money)
    if paying == 1:
        brewing = brew(user_input, resources)
        if brewing == 1:
            print(f"Here is your {user_input} coffee and change of {round(money-price_list[user_input],2)} dollars. ")