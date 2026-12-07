class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius


r = float(input("Enter the radius: "))

c = Circle(r)

print("Area of circle:", c.area())
print("Perimeter of circle:", c.perimeter())
