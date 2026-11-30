from abc import ABC , abstractmethod
class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("I can walk and run")
class Dogs(Animal):
    def move(self):
        print("I can bark")
class Lions(Animal):
    def move(self):
        print("I can roar")
class Snakes(Animal):
    def move(self):
        print("I can crawl")
H=Human()
H.move()

D=Dogs()
D.move()

L=Lions()
L.move()

S=Snakes()
S.move()