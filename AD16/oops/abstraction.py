from abc import ABC
class vehicle(ABC):
    #abstract method
    #@abstractmethod
    def start(self):
        pass
vehicle 

#




#example2:
from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class dog(animal):
    def sound (self):
        print("dog barks")
d1 = dog()
d1.sound()


#mutliple abstract method
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class rectangle(shape):
    def area(self):
        print("area formula")
    def perimeter(self):
        print("perimeter formula")
r1 = rectangle()
r1.area()
r1.perimeter()

class animal(ABC):
    @abstractmethod
    def sound(self):
        pass
    #normal method
    def sleep(self):
        print("sleeping")
class dog(animal):
    def sound(self):
        print("dog barking")
d2 = dog()
d2.sound()
d2.sleep()

#payment system:
#pay()
class paymentgateway(ABC):
    @abstractmethod
    def pay(self):
        pass
class phonepay(paymentgateway):
    def pay(self):
        print("paid using phonepay")
class paytm(paymentgateway):
    def pay(self):
        print("pay using paytm")
pt = paytm()
pt.pay()
pp = phonepay()
pp.pay()

#create an abstract class paymentgateway with two abstract methods 
#1.pay
#2.refund
#but amount ->parameter
#create child class implementations
#1.creaditcardpay
#2.upi pay
class paymentgateway(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class pay(paymentgateway):
    def pay(self):
        print("paid using phonepay")
class refund(paymentgateway):
    def pay(self):
        print("refund is money")
# Child Class
class CreditCardPay(paymentgateway):

    def pay(self,amount):
        print("Paid using Credit Card")

    def refund(self,amount):
        print("Refunded to Credit Card")


# Object Creation
cc = CreditCardPay()
cc.pay(1000)
cc.refund(1500)

#create an abstract class employee
#with methods:
#caluculate_salary()
#create:
#fulltime employee
#parttime employee
#rules:full

from abc import ABC, abstractmethod

# Abstract Class
class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass


# Full-Time Employee
class FullTimeEmployee(Employee):
    def cluculate_salary(self):
        return 50000

    

# Part-Time Employee
class PartTimeEmployee(Employee):
    def __init__(self,hour):
        self.hour = hour
    def claculate_salary(self):
        return self.hour*500
        
# Objects
#c1 = FullTimeEmployee()
#c2 = PartTimeEmployee(40)
#print(c1.caluculate_salary())
#print(c2.calculate_salary())





''''''''
#food delivery system:
#create an abstract classs restaurant
#with methods:
#prepare_food()
#delivery_time()
#create child classes:
#1.pizzashop
#2.burgershop
#
from abc import ABC, abstractmethod

# Abstract Class
class restaurant(ABC):

    @abstractmethod
    def prepare_food(self):
        pass
    def delivery_time(self):
        pass


# child1
class pizzashop(restaurant):
    def prepare_food(self):
        print("prepare the pizza")
    def delivery_time(self):
        print("delivery time:3.00pm")

# child2
class burgershop(pizzashop):
    def prepare_food(self):
        print("prepare the burger")
    def delivery_time(self):
       print("delivery the time:2.00am")
#object:
# Objects
p = burgershop()
p.prepare_food()
p.delivery_time()

print()

b = pizzashop()
b.prepare_food()
b.delivery_time()


#method:
#caluculate 
#ride booking application 
#class ->ride
#method:caluculate_fare(distance)
#child:1.bikeride,2.carride,3.autoride
class ride(ABC):
    def caluculate_fare(self,distance):
        pass
class bikeride(ride):
    def caluculate_fare(self, distance):
        pass
class carride(ride):
    def caluculate_fare(self, distance):
       return distance*20
class autoride(ride):
    def caluculate_fare(self, distance):
        return distance * 15
b1 = bikeride()
c1 = carride()
c1.caluculate_fare()


''''''
#magic methods/dunder
#dunder -->double underscore