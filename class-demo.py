class Shape:
    def __init__(self, dim1):
        self.dim1 = dim1
    def area(self):
        return 0

class Square(Shape):
    def area(self):
        return self.dim1 * self.dim1

class Rectangle(Shape):
    def __init__(self, dim1, dim2):
        super().__init__(dim1)
        self.dim2 = dim2
    def area(self):
        return self.dim1 * self.dim2
    
sq = Square(4)
rect = Rectangle(4, 5)
print("Area of Square:", sq.area())
print("Area of Rectangle:", rect.area())
print(sq)
print(rect)