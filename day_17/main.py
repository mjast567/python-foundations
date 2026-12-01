class User:
    def __init__(self, username, password):
        print("New user is created")
        self.username = username
        self.password = password
        self.followers = 0
        self.following = 0
    def follow(self, user):
        self.following += 1
        user.followers += 1
user_1 = User("angela","1234")
user_2 = User("ala","4321")
print(user_1.username)
print(user_1.password)
user_1.follow(user_2)
print(user_1.following)
print(user_2.followers)