from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    length = 5
    breadth = 3

    def calculate_area(self):
        print("Area of Rectangle:", self.length * self.breadth)

class Circle(Shape):
    radius = 4

    def calculate_area(self):
        print("Area of Circle:", 3.14 * self.radius * self.radius)

rect = Rectangle()
rect.calculate_area()

cir = Circle()
cir.calculate_area()
