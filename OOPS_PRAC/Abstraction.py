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