#what is encapsulation:
#no encapsulation
balance = 50000 
balance = -50000
#encapsulation:
class bank:
    def __init__(self):
        self.balance = 10000
    def deposit(self,amount):
        self.balance +=amount
    def show_balance(self):
        print(self.balance)
b1 = bank()
b1.deposit(5000)
b1.show_balance() #data and methods are bound
#data hiding
#restricting access to direct variables

''''''
#goal:prevent the data modifications misues
#1.public
#2.protected
#3.private

''''''
#1.public:members can be 


#try to access using name mangling
class student:
    def __init__(self):
        self.__marks = 90
s1 = student()
#i am using name mangling to access
print(s1._student__marks)

#self.__marks
#      |
#python will convert
#      |
#self._student__marks
'''
'''
#access modifiers    |  syntax        |   access 
#1.public               variable         yes
#2.protected            _variable        yes(convention only)
#3.private              __variable       no directly

#task:create a class named "bank account"
#balance -->private
#deposit
#withdraw amount



''''''''
class BankAccount:
    def __init__(self):
        self.__balance = 10000 # Private attribute

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")
    #else:
    print("Invalid deposit amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance or invalid amount")

    def display_balance(self):
        print(f"Current Balance: {self.__balance}")


# Example usage
#account = BankAccount(1000)

#account.deposit(500)
#account.withdraw(300)
#account.display_balance()

''''''
#getters and setters:
#getters --read the data
#setters -->modify/update the data

#why use?
student.marks = -90
#no validation

#without getters and setters
class student:
    def __init__(self):
        self.marks = 90
s1 = student()
s1.marks = -50 #accepted
print(s1.marks)
#using getters and setters
class student:
    def __init__(self):
        self._marks = 90
    #getter method
    def get_marks(self):
        return self.__marks
    #setter method
    






''''''''
#task:create a class bankamount
#create getter for returning balance
#create setter for updating balance
#amount >= 0

class BankAmount:
    def __init__(self):
        self.__balance = 10000

    # Getter
    def get_balance(self):
        return self.__balance

    # Setter
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative")
    







''''''
class student:
    def __init__(self):
        self.__marks = 90
    #getters
    @property
    def marks(self):
        return self.__marks
    #setters
    def marks(self,value):
        if value >=0:
            self.__marks = value
        else:
            print("invalid marks")
s1 = student()
print(s1.marks)
s1.marks = 90
print(s1.marks)



''''''''
#problem1:
#create a class student:
#requirements:
#private var -->marks
#method set_marks(marks)
#method get_marks()
#rules:
#marks must be b/w 0-100 otherwise print
#invalid marks

class Student:
    def __init__(self):
        self.__marks = 0

    # Getter
    @property
    def get_marks(self):
        return self.__marks

    # Setter
    
    def set_marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Invalid marks")

marks = int(input())
s = student()
s.set_marks(marks)
# Example usage
s = Student()
s.get_marks()
if 0<=marks <=100:
    print(s.get_marks())


''''''
#employee salary manager create a class named as employee
#requirements:
#1.private var - _salary
#2.salary should not be < 15000
#3.method increase_salary(percent)
#if invalid:invalid salary

class employee:
    def __init__(self):
        self.__salary = 0
    #
    def set_salary(self,salary):
        if salary >= 15000:
            self.__salary = salary
        else:
            print("invalid salary")
    def increase_salary(self,pecent):
        self.__salary += (self.__salary*pecent/100)
    def get_salary(self):
                          
'''
'''
class Shoppingcart:
    def __init__(self):
        self.__total = 0
    def add_item(self,price):
        if price > 0:
            self.__total += price
    def remove_item(self,price):
        if price <= self.__total:
            self.__total -=price
    def apply_discount(self,percent):
        if self.__total > 1000:
            self.__total -=(self.__total*percent)
    def get_total(self):




