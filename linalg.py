import math
class Vec2:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    def __add__(self, other):
        return Vec2(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vec2(self.x - other.x, self.y - other.y)
    def __mul__(self, scalar):
        return Vec2(self.x * scalar, self.y * scalar)
    def norm(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)
    def normalize(self):
        length = self.norm()
        if length == 0:
            return Vec2(0, 0)
        return Vec2(self.x / length, self.y / length)   
    def dot (self,other):
        return self.x * other.x + self.y * other.y

class Mat2:
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def __repr__(self):
        return f"Mat2({self.a}, {self.b} | {self.c}, {self.d})"

    def __mul__(self, vec):
        x = self.a * vec.x + self.b * vec.y
        y = self.c * vec.x + self.d * vec.y
        return Vec2(x, y)

def rotation(theta):
        c = math.cos(theta)
        s = math.sin(theta)
        return Mat2(c, -s, s, c)