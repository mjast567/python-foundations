import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
random_number = random.randint(0, len(friends)-1)
who_pays = friends[random_number]
who_pays_2=random.choice(friends)
print(who_pays)
print(who_pays_2)