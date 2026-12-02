import math

r = float(input("Enter radius of circle: "))
circle = math.pi * r * r
print("Area of Circle:", circle)

l = float(input("Enter length: "))
b = float(input("Enter breadth: "))
rectangle = l * b
print("Area of Rectangle:", rectangle)

base = float(input("Enter triangle base: "))
height = float(input("Enter triangle height: "))
triangle = 0.5 * base * height
print("Area of Triangle:", triangle)
