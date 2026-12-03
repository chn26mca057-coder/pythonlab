from graphics.rectangle import area as rectangle_area, perimeter as rectangle_perimeter
print("Rectangle Area:", rectangle_area(10, 5))
print("Rectangle Perimeter:", rectangle_perimeter(10, 5))

from graphics.circle import area as circle_area, perimeter as circle_perimeter
print("Circle Area:", circle_area(7))
print("Circle Perimeter:", circle_perimeter(7))

from graphics.threed_graphics.cuboid import area as cuboid_area, perimeter as cuboid_perimeter
print("Cuboid Area:", cuboid_area(5, 4, 3))
print("Cuboid Perimeter:", cuboid_perimeter(5, 4, 3))

from graphics.threed_graphics.sphere import area as sphere_area
print("Sphere Area:", sphere_area(7))
