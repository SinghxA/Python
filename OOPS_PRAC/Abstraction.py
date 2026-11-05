# Payment System
from abc import ABC , abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self,amount):
        pass

class UPI(Payment):

    def pay(self, amount):
        print("Processing UPI payment:", amount)

class Credit_card(Payment):

    def pay(self,amount):
        print("YOUR PAYMENT IS SUCCESSFULL", amount)


user1 = Credit_card()
user1.pay(3800)

# This is called Method Overriding.
# Child class apne parent class ke method ko apni implementation se
#  define karti hai.

# Notification System

# from abc import ABC , abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self,message):
        pass

class Email(Notification):
    def send(self,message):
        print("THE EMAIL SEND SUCCESSFULLY:" , message)

class SMS(Notification):
    def send(self,message):
        print("THE MESSAGE SEND SUCCESSFULLY:" , message)

class WhatsApp(Notification):

    def send(self, message):
        print("Sending WhatsApp message:", message)



rahul=Email()
priya=SMS()
fiju=WhatsApp()

rahul.send("Hi.....")
priya.send("WELCOME to new office....")
fiju.send("YOOO....")


# ///////////////////////////////////////

# Enforce a common contract and hide implementation details.

'''An abstract class defines a common contract for its
child classes. It ensures that every child class implements 
the required methods,making the code more consistent and reliable'''



from abc import ABC , abstractmethod

# Car defines WHAT operations are compulsory.
# Sportscar defines HOW those operations work.


class Car(ABC):

    @abstractmethod
    def start_engine(self):
        
        pass

    @abstractmethod
    def shift_gear(self,gear):
        pass

    @abstractmethod
    def accelerate(self):
        pass

    @abstractmethod
    def brake(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass


class Sportscar(Car):


    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
        self.is_engine_on = False
        self.current_speed = 0
        self.current_gear = 0


    def shift_gear(self, gear):
        if not self.is_engine_on:
            print("Engine is off! Cannot Shift Gear.")
            return

        self.current_gear = gear

        print(self.brand, self.model, ": Shifted to gear", self.current_gear)


    def accelerate(self):
        if not self.is_engine_on:
            print("Engine is off! Cannot accelerate.")
            return

        self.current_speed += 20

        print(self.brand, self.model, ": Accelerating to", self.current_speed, "km/h")

    def brake(self):
        self.current_speed -= 20

        if self.current_speed < 0:
            self.current_speed = 0

        print(self.brand, self.model, ": Braking! Speed is now", self.current_speed, "km/h")


    def stop_engine(self):
        self.is_engine_on = False
        self.current_gear = 0
        self.current_speed = 0

        print(self.brand, self.model, ": Engine turned off.")

    def start_engine(self):
        self.is_engine_on = True
        print(self.brand, self.model, ": Engine starts with a roar!")



my_car= Sportscar("FORD","MUSTANG")

my_car.start_engine()
my_car.shift_gear(1)
my_car.accelerate()
my_car.shift_gear(2)
my_car.accelerate()
my_car.brake()
my_car.stop_engine()
  
