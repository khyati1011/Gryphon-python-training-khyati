from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class Gpay(Payment):
    def pay(self):
        print("paid via gpay")

class Cash(Payment):
    def pay(self):
        print("paid via cash")


g=Gpay()
g.pay()

c= Cash()
c.pay()