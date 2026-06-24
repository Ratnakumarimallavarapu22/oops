class digitalwallet:
    def __init__(self, username, balance,password):
        self.username = username
        self.__balance = int(balance)
        self.__password = password
        self.__history = 0
    def deposit(self, amount):
        self.__balance += amount
        self.__history += 1
        print("deposit successfully")
    def withdraw(self,amount,password):
        if self.__password != password:
            print("invalid password")
        elif self.__balance < amount:
            print("insufficient balance")
        else:
            self.__balance -= amount
            self.__history += 1
            print("withdrawal successful")
    def check_balance(self,password):
        if self.__password == password:
            print("balance:",self.__balance)
        else:
            print("invalid password")
    def show_history(self):
        print("transaction count:",self.__history)
