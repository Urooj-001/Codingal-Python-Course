print("---WELCOME TO THE WORLD OF BMW's AND FERRARI's!!---")
print()
class BMW():
    def fuel_type(self):
        print("BMW uses premium unleaded gasoline.")
    def max_speed(self):
        print("BMW can speed up to 250 km/h.")
    def type(self):
        print("Top 5 picks for you- BMW M4 Competition , BMW M5 , BMW X6 M Competition , BMW M3BMW 7 Series . BMW 3")
class Ferrari():
    def fuel_type(self):
        print("Ferrari uses high-octane premium petrol.")
    def max_speed(self):
        print("Ferrari can speed up to 350 km/h.")
    def type(self):
        print("Top 5 for you- Ferrari 12Cilindri, Ferrari Amalfi ,Ferrari Purosangue , Ferrari 849 Testarossa , Ferrari F80")

car1 = BMW()
car2 = Ferrari()
for car in (car1,car2):
    car.fuel_type()
    car.max_speed()
    car.type()

