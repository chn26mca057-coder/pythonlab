class Rectangle:
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

    def perimeter(self):
        return 2 * (self.l + self.b)


r1 = Rectangle(10, 5)
r2 = Rectangle(8, 6)

print("Area 1:", r1.area())
print("Perimeter 1:", r1.perimeter())

print("Area 2:", r2.area())
print("Perimeter 2:", r2.perimeter())

if r1.area() > r2.area():
    print("Rectangle 1 is bigger")
elif r1.area() < r2.area():
    print("Rectangle 2 is bigger")
else:
    print("Both are equal")