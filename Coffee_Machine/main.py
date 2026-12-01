import menu
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
coffee_menu = Menu()
money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
coffe_machine_on = True
while coffe_machine_on:
    choice = str(input("Please choose a coffee(latte,espresso,cappuccino): ").lower())
    if choice == "report":
        coffee_maker.report()
        money_machine.report()
    elif choice == "off":
        coffe_machine_on=False
    elif choice in coffee_menu.get_items():
        try:
            drink = coffee_menu.find_drink(choice)
            if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
        except AttributeError:
            print("You need to put in a full name 🧐")
    else:
       print("Incorrect coffee name")