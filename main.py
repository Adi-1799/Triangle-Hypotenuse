import math

a = float(input("Enter side 'a' of the triangle: "))
b = float(input("Enter side 'b' of the triangle: "))

c = math.sqrt(pow(a, 2) + pow(b,2))

print(f"The hypotenuse of the triangle is {round(c, 2)}")