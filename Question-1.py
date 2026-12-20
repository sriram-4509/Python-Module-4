# Classes and Objects: Calculate the Area of a Circle

import math

class cse:
    def mech(self, radius):
        area = math.pi * (radius ** 2)
        print(f"Area of the circle: {area:.2f}")

r = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(r)
