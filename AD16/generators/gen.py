#small chunks
#when needed
#simply generators work in the same format
# problem list:
list

#= [1,2,3,4,5]
#entire list is stored in memory
#nums




#generator : produce values one at a time only when it is needed saves memory
#yield keyword:yield pauses the function and remembers the state


#example:
def numbers():
    yield 1
    yield 2
    yield 3
x = numbers()
print(x)

#access  the numbers
print(next(x))
print(next(x))

numbers() #call
#|
#generator created

#1.first next()
#yield 1 -->1
#function paused
#2.second next()
#rasume from previous position

#3.third next



#generators

#diff between return and yeild
#return                         yeild
#ends the function              pauses the function
#returns single value will 


def test():
    return 1
    return 2
print(test())
#with yield
def test():
    yield 1
    yield 2
for i in numbers():
    print(i)

    ''''''
#for loop uses iter(),next() internal
#create a generator for 
def even_number(limit):
    num = 2
    while num <= limit:
        yield num
        num +=2
x = even_number(10)
for i in x:
    print(i)
''''''
#num = 2 -->yield 2 ->2
#pause
#resume
#num = 4 -->yield 6 ->6
#pause
#memory efficiency
nums = [i for i in range(10000)]
#generator
nums = (i for i in range(1000000)) 
#only the current value
#lazy evaluation
#values are generated when needed genertors are lazy
#write a program for fibonacci using generators
def fibonacci(limit):
    #first two numbers
    a = 0
    b = 1
    #loop untill the limit
    while a<= limit:
    #generator the current value


   #update the value
   a,b = a+b
x = fibonacci(20)
for i in x:

