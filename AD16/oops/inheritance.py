#syntax:
class parent:
    pass
class child(parent):
    pass

#basic example:
class animal:
    def eat(self):
        print("animal is eating")
class dog(animal):
    def  eat(self):
        print("animal is eating")
#have 
#for child class

d1 = dog()
d1.eat()
    

#dog class does not contains eat()
#           |
#python seaches in animal class
#          |
#method is 



      


#example:
class animal:
      def eat(self):
            print("eating")
class dog(animal):
      def bark(self):
            print("barking")
d1 = dog()
d1.eat()
d1.bark()



#problem1:create parent class animal with method sound()
#that should print animal makes sound

#problem2:create a  child class


# Parent class
class Animal:
    def sound(self):
        print("Animal makes sound")

# Child class
class Dog(Animal):
    def bark(self):
        print("Barking")

# Creating object
d = Dog()

# Calling inherited method
d.sound()

# Calling child method
d.bark()
      
#problem2:
class college:
     def student(self):
          print("student_name")
class student(college):
     def college(self):
          print("college_name")
s1 = student()
s1.college()
s1.student()


''''''
#problem3:create vehicle class with method start() car class inheriting vehicle sports car

class vehicle:
     def start(self):
          print("vehicle stared")
class car(vehicle):
     pass
class sportscar(car):
     def speed(self):
          print("speed")
sp = sportscar()
sp.speed()
sp.start()



''''''
#problem3:create a child class employee inheriting




#online course access system an online learning platform provides different levels of course access
#create a parent class course :with 
#->student_name
#create a method: access






          

#problem4:yearly bonus for

#write a program to

#input for

''''''
#method overriding?
#redefining 

class animal:
     def sound(self):
          print("animal makes sound")
class dog(animal):
     #same name as parent class
     def sound(self):
          print("dog barks")
d1 = dog()
d1.sound()


class parent:
     def __init__(self,name):
        self.name = name
        print("parent constructor")
class child(parent):
     def __init__(self,name):
          super().__init__(name)
          print(self,name)
          
          print("child constructor")
c1 = child("ratna")
print(c1.name)



#IMPORTANT
#MRO:method resolution order
#order in which python searches methods
#
''''''
class a:
     def show(self):
          print("class a")
class b(a):
     pass
class c(a):
     pass
class d(b,c):
     pass
d1 = d()
d1.show
print(d.mro())
