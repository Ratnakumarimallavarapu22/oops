#decorators: add the  extra functionality without changing the original function
#gift wrapper: extra layer,beauty
# decorator = wrapper around the function
#why decorators are needed?
#logging:aunthentication,timing,validation
#if no decorators
#1.repeated code
#2.messy programs
''''''
def greet():
    print("hello students")
#in python --functions are 
# treated like variable 
def greet():
    print("hello students")
x = greet
x()

#nested functions
def outer():
    def inner():
        print("inner side")
    inner()
outer()
#returning the function
def outer():
    def inner():
        print("inner side")
    return inner
x = outer
x()
''''''
#outer() called
#  |
#returns the
#  |
#stored in x
# |x()-->executes inner

''''''
#simple decorator
def decorator_function(original_function):
    def wrapper():
        print("before function call")
        original_function()
        print("after function call")
    return wrapper
#original function:
def greet():
    print("hello students")

#apply manually
decorated = decorator_function(greet)
decorated()
''''''
greet()
#  |
# decorator_function() 
#  |
# wrapper created
# |
#extra  functionality is added
#shortcut 
#special symbol:@




''''''
@decorator_function
def greet():
    print("hello students")

    ''''''
#example:2
def smart_divide(func):
    def wrapper():
        print("checking before div")
        func()
        print("division is completed")
    return wrapper
@smart_divide
def divide():
    print(10/2)
divide()

#example:3
@decorator_function
def greet(name):
    print("hello",name)
    
greet("ratna")


#timer decorator 
import time
def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("execution time",end-start)
    return wrapper
@timer
def test():
    for i in range(10000):
        pass
    test()
#example:2
def login_required(func):
    def wrapper():
        print("checking the user login")
        func()
    return wrapper
@login_required

def dashboard():
    print("welcome to dashboard")