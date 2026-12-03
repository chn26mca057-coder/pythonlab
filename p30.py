square = lambda a: a * a
rectangle = lambda l, b: l * b
triangle = lambda b, h: 0.5 * b * h

a = int(input("Enter side of square: "))
print("Area of Square:", square(a))

l = int(input("Enter length: "))
b = int(input("Enter breadth: "))
print("Area of Rectangle:", rectangle(l, b))

b = int(input("Enter base: "))
h = int(input("Enter height: "))
print("Area of Triangle:", triangle(b, h))