#what is polymorphism?
#poly --> many
#morphism -> 

#same method/operators will behave 
#example:
print(5+3) #8
print("hello"+"world") #helloworld


#same operators
#     |
#but different behaviors
#types of polymorphism:
#1.compile time
#2.run time polymorohism

#compile time -- method overloading
#no method overloading in python

#method overloading:
#same method names
#      +
#diff parameters
#defualf arguments

#  *args  ---var len arguments
#java -->add(int,int) 
#      ->add(int,int,int)
#python approach:
class caluculator:
    def add(self,a,b,c=0):
        print(a+b+c)
c1 = caluculator()
c1.add(10,20)
c1.add(10,20,30)

#run time polymorphism:

#-->method overriding
#
class bird:
    def fly(self):
        print("bird flying")
class eagle(bird):
    def fly(self):
        print("eagle is flying ")
e1 = eagle()
#method is choosen during run time
e1.fly()

#duck typing in python
#python focuses on
#behavior not object type
#
class duck:
    def sound(self):
        print("quack")
class dog:
    def sound(self):
        print("myam")
def make_sound(obj):
    obj.sound()
d1=duck()
d2=dog()
make_sound(d1)
make_sound(d2)



