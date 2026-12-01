from traceback import format_list

fruits = ["Apple", "Peach", "Pear"]
counter = 0
for fruit in fruits:
    print(fruits[counter])
    counter +=1
counter2 = len(fruits)-1
for fruit in fruits:
    print(fruits[counter2])
    counter2 -=1
print("teraz to")
for fruit in fruits:
    print(fruit)
    print(fruit+" pie")

