class Student:
    pass

s1 = Student()
s1.name = "ratna"
s1.branch ="cse"

#example with constructor
class student:

    def __init__(self):
        self.name = "ratna"
        self.age = 20
obj1 = student()
print(obj1.name)

''''''
#self -->current object (obj1)
#self -->obj1

#costructor with parameters 
''''''
class student:

    def __init__(self,name,age):
        self.name = name
        self.age = age
obj2 = student("ratna",20)
print(obj2.name)
print(obj2.age)
''''''
#self -->obj2
#name:"ratna"
#age:20
#obj2____
#name = "ratna"
#age = 20

#step by step
#1.object memory allocated
#2.__init__ is called automatically
#3.self points to objects
#4.variables initialized
#5.object returned
''''''


class test:
    def __init__(self):
        print("default constructor")
t = test()
#parameterized constructor





''''''
class student:
    def __init__(self):
        print("constructor")
    #normal method
    def display(self):
        print("normal method") 
c1 = student()


''''''
#instance variable:
class student:
    def __init__(self,name,marks):
        #instance variables
        self.name = name
        self.marks = marks
s1 = student("ratna",95)
s2 = student("rat",98)

print(s1.marks)
print(s2.marks)

#s1 object:
name = "ratna"
marks = 95
#s2 objects:
name = "rat"
marks = 98
#objects do not share instance variable
''''''
#instance methods
class student:
    def __init__(self,name,marks):
        #instance variable
        self.name = name
        self.marks = marks
    #instance method
    def display(self):
        print(self.name)
        print(self.marks)
s1 = student("ratna",95)
s1.display()

''''''
#s1.display()
#student.dispaly(self)
#|
class student:
    pass
s1 = student()
s1.name = "ratna"
s1.age = 20
print(s1.name)

''''''
#class variables:
class student:
    college_name = "CITY"
    def __init__(self,branch):
        #instance variable
        self.branch = branch
        #normal method
    def display(self):
      print(self.college_name)
s1 = student("")
s1 = student("")
print(s1.college_name)
print(s1.college_name)
                 

''''''
class student:
    def show(self):
        print(self)
s1 = student()
s2 = student()
print(s1)
print(s2)
s2.show()


''''''
#student class
#------------
#college = CITY #stored in college

class employee:
    company = "google"
    def display(self):
        print(self.company)
e = employee()
#two ways access:
print(e.company)
#no object use
print(employee.company)
''''''
#calss methods:work with class variables operate on class level data
#@classmethod - decorator
''''''
#basic example for class method

class student:
    college = "CITY"
    @classmethod
    def show_college(cls):
        print(cls.college)



''''''
#@classmethod:
#decorator which tells python:
#this method belongs to class not object
#self -->current object


#task1:create a class named as employee
#create once class var
#use @classmethod to apply
#on method  company_name



''''''
class employee:
    company = "google"
    @classmethod
    def change_company(cls,new_name):
     cls.company = new_name
employee.change_company =("google")
print(employee.company)
''''''
# diff b/w instance method and class method

#instance method          |     class method
#works on the object data     works on the class data
#uses self                    cls - current class
#need object  
#

''''''
class student:
    college = "CITY"
    #instance method:refers object
    def instance_method(self):
        print("instance method")
    #class method:refers class
    @classmethod
    def class_method(cls):
        print("class method")



#static method example:
class calculator:
    @staticmethod # helper method
    def add(a,b):
        return a+b
print(calculator.add(10,20)) 


#task:create a class named as student
#create constructor
#class variable
#instance variable
#instance method
#class method
#static method




class student:
    college_name = "CITY"
    def instance_method(self):
        print("instance method")
    #class method:refers class
    @classmethod
    def class_method(cls):
        print("class method")
        #instance variable
    def __init__(self,name,branch):
        self.name = name
        self.branch = branch
s1.student = ("ratna","cse")
s2.student = ("rat","ece")
print(s1.student)
print(s2.student)  
class calculator:
    @staticmethod # helper method
    def add(a,b):
        return a+b
print(calculator.add(10,20)) 








    

