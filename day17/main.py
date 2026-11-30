class User:
    def __init__(self, user_id, username):
        self.id = user_id
        self.username = username
        self.follower = 0


user_1 = User("001", "Ryan")
user_2 = User("002", "Puzo")

print(user_1.follower)