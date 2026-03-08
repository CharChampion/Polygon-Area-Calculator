class Square:
    def __init__(self, side):
        self.side = side
    def show(self):
        print(self.side*self.side)

class Rectangle(Square):
    def __init__(self, side, side2):
        self.side2 = side2
        Square.__init__(self, side)
    def show(self):
        print(self.side*self.side2)

obj1 = Square(5)
obj1.show()
obj2 = Rectangle(7, 6)
obj2.show()