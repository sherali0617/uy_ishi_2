import os
os.system ("cls")

class User:
    def __init__(self, name, username):
        self.name = name
        self.username = username
        self.followers = []
        self.following = []

    def follow(self, user):
        self.following.append(user.username)
        print(f"@{self.username} => @{user.username} kuzata boshladi")

    def unfollow(self, user):
        if user.username in self.following:
            self.following.remove(user.username)
            print(f"@{self.username} => @{user.username} kuzatishni to'xtatdi")
        else:
            print(f"@{user.username} following ro'yxatida yo'q")

    def remove_follower(self, user):
        if user.username in self.followers:
            self.followers.remove(user.username)
            print(f"@{user.username} followers ro'yxatidan o'chirildi")
        else:
            print(f"@{user.username} followers ro'yxatida yo'q")


ali  = User("Ali Karimov", "ali_k")
vali = User("Vali Rahimov", "vali_r")
guli = User("Gulnora Saidova", "guli_s")

ali.follow(vali)
ali.follow(guli)


ali.unfollow(vali)

ali.followers = ["vali_r", "guli_s"]
ali.remove_follower(vali)

print(f"\n@{ali.username} following: {ali.following}")
print(f"@{ali.username} followers: {ali.followers}")