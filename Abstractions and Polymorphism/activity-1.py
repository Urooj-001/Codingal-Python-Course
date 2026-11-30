#for abstract use abc module
from abc import ABC
class AbsClass(ABC):
    def print(self,x):
        print("Passed Value: ",x)

    def task(self):
        print("We are inside the abstract class task")

class test_class(AbsClass):
    def task(self):
        print("We are inside the test class")

test_obj = test_class()
test_obj.task()
test_obj.print(100)