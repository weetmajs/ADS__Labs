import random
import math


class Triangle:
    def __init__(self):
        while True:
            self.x1 = random.randint(-10, 10)
            self.y1 = random.randint(-10, 10)
            self.x2 = random.randint(-10, 10)
            self.y2 = random.randint(-10, 10)
            self.x3 = random.randint(-10, 10)
            self.y3 = random.randint(-10, 10)
            if self.area() > 0:
                break

    def area(self):
        return abs(
            (self.x1 * (self.y2 - self.y3) +
             self.x2 * (self.y3 - self.y1) +
             self.x3 * (self.y1 - self.y2)) / 2
        )

    def perimeter(self):
        a = math.dist((self.x1, self.y1), (self.x2, self.y2))
        b = math.dist((self.x2, self.y2), (self.x3, self.y3))
        c = math.dist((self.x3, self.y3), (self.x1, self.y1))
        return a + b + c

    def __repr__(self):
        return f"T(({self.x1},{self.y1}),({self.x2},{self.y2}),({self.x3},{self.y3})) A={self.area():.2f} P={self.perimeter():.2f}"
