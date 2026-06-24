class InvalidUsernameError(Exception):
    pass

class UserNotFoundError(Exception):
    pass

class ShortUsernameError(Exception):
    pass

class LoginSystem:
    def _init_(self, users):
        self.users = users

    def login(self, username):
        if len(username) < 4:
            raise ShortUsernameError("Username length must be at least 4")

        if not username.isalpha():
            raise InvalidUsernameError(
                "Username should contain only alphabets")
        valid_users = [user.lower() for user in self.users]

        if username.lower() not in valid_users:
            raise UserNotFoundError("User not found")

        print("Login Successful")
# Input
n = int(input())
users = []

for _ in range(n):
    users.append(input())

username = input()

try:
    system = LoginSystem(users)
    system.login(username)
except Exception as e:
    print(e)
    
