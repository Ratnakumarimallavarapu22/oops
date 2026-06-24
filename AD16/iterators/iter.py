#iterators:gives one element at a time on demand 
#python refers iterators:
#memory efficiency
#controlled acces

#Iterable:is an object can be looped
#1.list
#2.tuple
#3.set
#4.dict#
#5.string
#examples:
nums = [10,20,30,40]
                      
for x in nums:
    print(x)
#syntax:
''''''
iterable_object = [1,2,3,4]
it = iter(iterable_object)
print(it)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
#element printed then pause
print(next(it))

#list
#   |
 #iter()
 #  |
#iterator


''''''
[1,2,3,4]
it = iter(nums)
while True:
    try:
        x = next(it)
        print(x)
    except StopIteration:
        break

    ''''''
    nums = [2,3,4]
    it = iter(nums)
    print(next(it))
    print(next(it))
    print(next(it))
   # print(next(it)) #stop iteration

name = "python"
it = iter(name)
print(next(it)) #p #string object
t = (1,2,3)
it = iter(t)
print(t)#string object#(1,2,3) #tuple iterator object

d = {"a":10,"b":20}
it = iter(d)
print(next(it))

#iterator no:
nums = [i for i in range(100000)]
#huge memory
#iterator approach
nums = iter(range(10000))
#only the current element
#will be processed


''''''
#creating a custom iterator 
#count
class Count:
    #constructor
    def _init_(self,limit):
        self.num = 1
def _iter_(self):
    return self
def _next_(self):
    if self.num > self.limit:
        raise StopIteration
    x = self.num
    self.num +=1
    return x
#object creation
#c = Count(5)
#for i in c:
 #   print(i)






''''''
#create a custom iterator
#for even numbers
class evennumbers:
    #constructor method
    def __init__(self,limit):
        self.num = 2
        #max limit
        self.limit = limit
#this method makes the object iterable
#it returns the iterator object 
    def __iter__(self):
     return self
#next value during iteration
    def __next__(self):
     if self.num > self.limit:
        raise StopIteration
     x = self.num
     self.num += 2
     return x
e = evennumbers(10)
for i in e:
    print(i)
    

#how loop in python works internal
#iterators  ---will be used iternally
 
nums  = [1,2,3,4]
