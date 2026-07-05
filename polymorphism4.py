class Vehicle():
    def start(self):
        print("vehicle started")
class Car(Vehicle):
    def start(self):
        print("car started")
v1=Car()
v1.start()                