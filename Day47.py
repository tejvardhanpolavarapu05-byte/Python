'''
class Father:
    """Father class will have some property value"""
    def __init__(self,fproperty):
        self.property = fproperty
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    def __init__(self,kproperty,fproperty):
        super().__init__(fproperty)
        self.kproperty=kproperty
    def kid_property(self):
        print(f'Kid own property is {self.kproperty}')
        print(f'Kid Final property is \
                 {self.kproperty +self.fproperty1}')
#val=Kid(500000)
#val.kid_property()
#g=Father(650000)
#g.father_property()
data=Kid(500000,1000000)
data.kid_property()
data.father_property()


#Now let us understand ----> Method Overriding ----> What if parent class and
#child has same instance method names,now it overrides so it avoid
#we can either change the method name or use super().method()

#Area Calculation scenarios
class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x=x #instance attributes
        #instance method
    def sarea(self):
        print(f'Area of Square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x) #calling superclass constructor
        self.y=y
    def rarea(self):
        print(f'Area of Rectangle is {self.x*self.y}')
cal=Rectangle(7,5)
print(dir(cal))
cal.rarea()
cal.sarea()



class Square:
    """Square Area calculation with constructor and method overriding"""
    def __init__(self,x):
        self.x=x #instance attributes
        #instance method
    def area(self):
        print(f'Area of Square is {self.x * self.x}')
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x) #calling superclass constructor
        self.y=y
    def area(self):
        super().area() #calling superclass method
        print(f'Area of Rectangle is {self.x*self.y}')
#f=Rectangle(7,8)
#f.area()
x,y=map(float,input("Enter the values:").split(','))
result=Rectangle(x,y)
result.area()

#multiple Inheritance ---> One Child class accquiring properties from
#multiple parent classes...

class Baseclass1:
       pass
class Baseclass2:
       pass
class Baseclass3(Baseclass1,Baseclass2):
       pass

#Whatsapp Scenario:

class Users:
    """Users with simple feature"""
    def send_message(self):
        print("Sending Message")

class Notifications:
    """User sending notifications"""
    def notification(self):
        print("Notification Sent")

class PremiumUsers(Users,Notifications):
    """Premium User"""
    def premium(self):
        print("Accsessing Premium Features")
u1=PremiumUsers()
u1.send_message()
u1.notification()
u1.premium()
'''
#Multilevel ---> One Class accquires properties from another class in level by level
'''
class GrandParent:
      pass
class Parent(GrandParent:
      pass
class Child(Parent):
      pass
'''
class Users:
    def make_calls(self):
        print("Making Video calls")
class BusinessUsers(Users):
    def create_catalog(self):
        print("Display Catalog")
class VerifiedBusinessUsers(BusinessUsers):
    def verification_badge(self):
        print("Blue Tick Verified")
user1=VerifiedBusinessUsers()
user1.make_calls()
user1.create_catalog()
user1.verification_badge()
user2=BusinessUsers()
user2.create_catalog()
user2.make_calls()













