from abc import ABC,abstractmethod 
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def recipt(self):
        pass
class amount(Payment):
        def pay(self):
             user_name = "Shahid"
             user_id = 123343
             amount = 1000
             
        print("paid Successful")
        def recipt(self):
             user_name = "Shahid"
             user_id = 123343
             amount = 1000
        print("recipt generated")
class Gpay(Payment):
        def pay(self):
            print("paid Successful using Gpay")
        def recipt(self):
            print("recipt generated using Gpay")
class CreditCard(Payment):
        def pay(self):
            print("paid Successful using Credit Card")
        def recipt(self):
            print("recipt generated using Credit Card")
p = amount()
g = Gpay()
c = CreditCard()  

p.pay()
p.recipt()
g.pay()
g.recipt()
c.pay()
c.recipt()
        
