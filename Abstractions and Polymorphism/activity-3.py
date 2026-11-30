#for polymorphism use the common interface (for)

class India():
    def type(self):
        print("India is a developing country.")
    def languange(self):
        print("Hindi is widely spoken languange in India.")
    def capital(self):
        print("Delhi is the capital of India.")

class USA():
    def type(self):
        print("USA is a developed country.")
    def languange(self):
        print("English is the languange of USA.")
    def capital(self):
        print("Washington,D.C is the capital of USA.")

obj_ = India()
obj2_ = USA()
#common interface
for country in (obj_,obj2_):
    country.type()
    country.languange()
    country.capital()
