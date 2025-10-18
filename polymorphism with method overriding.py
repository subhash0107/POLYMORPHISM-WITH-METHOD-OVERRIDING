class Vehicle:
        def describe(self):
                print("This is a generic vehilcle.")

class Car(Vehicle):
        print("This is a RANGE ROVER AUTO BIOGRAPHY WITH 85INCH ALLOY WHEELS AND V12 ENGINE WITH HIGH SPEED TURBO car.")

class Motorcycle(Vehicle):
        def describe(self):
                print("This is a fast motorcycle.")

# Make objects from each class
vehicle = Vehicle()
car = Car()
motorcycle = Motorcycle()

