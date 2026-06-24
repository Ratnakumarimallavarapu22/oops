#def function_name(parameters)
"""docstring"""
#statements
#return statements
#def -->keyword
#function_name -->identifiers
#parameters -->input
#return -->output

#def hello():



#1.base case
#condition where the recursion stops
#2.recursive case
#function calls itself with a smaller  input

''''''

def hello(n):
    if n==0:  #base condition
        return
    print("hello")
    #recursive call
    hello(n-1)
hello(5)

''''''


#call stack:LIFO(last in first out)
#stores function calls in memory
#every function call:
#gets added to stack removed after the completion

def fun1():
    print("Fun1")
    fun2()
def fun2():
    print("func2")
fun1()

''''''
def count(n):
    if  n==0:
         return
    print("before:",n)
    count(n-1)
    print("after:",n)
count(5)
#add in stack and removed from stack  if work is done
#0.count(0) #pop #base condition
#1.count(1)#pop


#code before recursive call:
#-->executes while going down
#code after recursive call
#-->executes while returning
''''''
#5! = 5 * 4 * 3*2*1




''''''
#task:n = int(input("Enter number of elements: "))

#def sum_n(n):
#    if n==1:
#        return 1
#    return n+sum_n(n-1)
#sum(5) = 5+sum(4)
#sum(4) = 4+sum(3)
#sum(3) = 3+sum(2)
''''''
#fibonacci
#fib(n)=fib(n-1)+fib(n-2)
def fib(n):
    if n <=1:
        return n
    
    #problem5:check palidrome string using recursion






''''''
#problem6:print the numbers from n to 1
#n = 5
#5 4 3 2 1
n = 5

for i in range(n, 0, -1):
    print(i, end=" ")



''''''
#problem5:find the largest element in an array using recursion
#input:[3,9,2,15,7]
#output:15

#main idea:
#compare current element with max of remaining array
arr = [3,9,2,15,7]  
#call     n    arr[n-1]        what it does                         return
#1        5    arr[4]=7        max(7,find_max(arr,4))               wait
#2        4    arr[3]=15       max(15,find_max(arr,3))
#3        3    arr[2]=2        max(2,find_max(arr,2))
#4        2    arr[1]=9        max(9,find_max(arr,9))
#5        1    arr[0]=3        max(3,find_max(arr,3))

def find_max(arr,n):
    return max(arr[n-1],find_max(arr,n-1))




''''''
#another example: 

def is_sorted(arr, index=0):
    if index == len(arr)-1:
        return True
    if arr[index] > arr[index+1]:
        return False
    return is_sorted(arr,index+1)




