'''# Parking Slot Management System

slots = int(input("Enter total number of parking slots: "))
parking = []
while True:
    print("\nPARKING MANAGEMENT SYSTEM")
    print("1.Park Car\n2.Remove Car\n3.Slots Available\n4.Display\n5.Exit")
    choice = input("Enter your choice:")

    if choice == '1':
        if len(parking) < slots:
            no = input("Enter car number:")
            parking.append(no)
            print("Car parked successfully")
        else:
            print("Parking is FULL\nPlease wait")

    elif choice == '2':
        if len(parking) == 0:
            print("Parking is Empty")
        else:
            no = input("Enter car number to remove:")
            if no in parking:
                parking.remove(no)
                print("Car removed successfully")
            else:
                print("Car not found in parking")

    elif choice == '3':
        available = slots - len(parking)
        print("Available slots:", available)

    elif choice == '4':
        if len(parking) == 0:
            print("Parking is Empty")
        else:
            print("Parked Cars:")
            for car in parking:
                print(car)

    elif choice == '5':
        break

    else:
        print("Invalid choice")'''



'''
class Vehicle:
    def __init__(self, number, hours):
        self.number = number
        self.hours = hours
    def calculate_fee(self):
        pass
class Car(Vehicle):
    def calculate_fee(self):
        return self.hours * 20
class Bike(Vehicle):
    def calculate_fee(self):
        return self.hours * 10
class ParkingSystem:
    def __init__(self, total_slots):
        self.total_slots = total_slots
        self.parking = []
    def park_vehicle(self):
        if len(self.parking) < self.total_slots:
            v_type = input("Enter vehicle type (car/bike): ").lower()
            number = input("Enter vehicle number: ")
            hours = int(input("Enter parking hours: "))
            if v_type == "car":
                vehicle = Car(number, hours)
            elif v_type == "bike":
                vehicle = Bike(number, hours)
            else:
                print("Invalid vehicle type!")
                return
            self.parking.append(vehicle)
            print("Vehicle parked successfully!")
        else:
            print("Parking is FULL!")
    def remove_vehicle(self):
        if len(self.parking) == 0:
            print("Parking is EMPTY!")
        else:
            number = input("Enter vehicle number to remove: ")
            found = False
            for vehicle in self.parking:
                if vehicle.number == number:
                    fee = vehicle.calculate_fee()
                    print("Parking Fee:", fee)
                    self.parking.remove(vehicle)
                    print("Vehicle removed successfully!")
                    found = True
                    break
            if not found:
                print("Vehicle not found!")
    def display(self):
        if len(self.parking) == 0:
            print("Parking is EMPTY!")
        else:
            print("Parked Vehicles:")
            for vehicle in self.parking:
                print(vehicle.number)
slots = int(input("Enter total parking slots: "))
system = ParkingSystem(slots)
while True:
    print("1.Park Vehicle\n2.Remove Vehicle\n3.Display Vehicles\n4.Exit")
    choice = input("Enter choice (1-4): ")
    if choice == '1':
        system.park_vehicle()
    elif choice == '2':
        system.remove_vehicle()
    elif choice == '3':
        system.display()
    elif choice == '4':
        break
    else:
        print("Invalid choice!")
'''


'''
from datetime import datetime

class Vehicle:
    def __init__(self, no):
        self.no = no
        self.in_time = datetime.now()

    def fee(self, hrs):
        pass

class Car(Vehicle):
    def fee(self, hrs):
        return hrs * 50

class Bike(Vehicle):
    def fee(self, hrs):
        return hrs * 20

class Parking:
    def __init__(self, slot):
        self.slot = slot
        self.list = []

    def park(self):
        if len(self.list) >= self.slot:
            print("Parking Full")
            return

        t = input("Vehicle type (car/bike): ").lower()
        no = input("Vehicle number: ")

        if t == "car":
            v = Car(no)
        elif t == "bike":
            v = Bike(no)
        else:
            print("Invalid type")
            return

        self.list.append(v)
        print("Parked at:", v.in_time.strftime("%H:%M:%S"))

    def remove(self):
        if not self.list:
            print("Parking Empty")
            return

        no = input("Enter vehicle number: ")

        for v in self.list:
            if v.no == no:
                out = datetime.now()
                diff = out - v.in_time
                hrs = diff.total_seconds() / 3600
                hrs = max(1, round(hrs))
                amt = v.fee(hrs)

                print("Entry Time:", v.in_time.strftime("%H:%M:%S"))
                print("Exit Time :", out.strftime("%H:%M:%S"))
                print("Hours     :", hrs)
                print("Fee       :", amt)

                self.list.remove(v)
                print("Vehicle Removed")
                return

        print("Vehicle Not Found")

    def show(self):
        if not self.list:
            print("No Vehicles Parked")
            return

        for v in self.list:
            print(v.no, "-", v.in_time.strftime("%H:%M:%S"))

s = int(input("Total Slots: "))
p = Parking(s)

while True:
    print("\n1 Park\n2 Exit\n3 Display\n4 Quit")
    ch = input("Choice: ")

    if ch == "1":
        p.park()
    elif ch == "2":
        p.remove()
    elif ch == "3":
        p.show()
    elif ch == "4":
        break
    else:
        print("Invalid Choice")
'''