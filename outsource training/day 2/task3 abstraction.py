from abc import ABC, abstractmethod

from abstraction import Payment

class shape:
    @abstractmethod
    def area(self):
        pass

    def perimeter(self):
        pass

class square(shape):
    def area(self):
        print("area of square is side * side")

class square(shape):
    def perimeter(self):
        print("perimeter of square is side * side")       

class square(shape):
    def area(self):
        print("area of square is side * side")         



class Cash(Payment):
    def pay(self):
        print("paid via cash")