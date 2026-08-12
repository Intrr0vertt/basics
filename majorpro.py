from datetime import datetime
import math

class Vehicle:
    def __init__(self, number):
        self.number = number
        self.entry_time = datetime.now()

    def calculate_fee(self, hours):
        pass

class Car(Vehicle):
    def calculate_fee(self, hours):
        return hours * 20

class Bike(Vehicle):
    def calculate_fee(self, hours):
        return hours * 10

class Truck(Vehicle):
    def calculate_fee(self, hours):
        return hours * 30

class ParkingSystem:
    def __init__(self, total_slots):
        self.total_slots = total_slots
        self.parked_vehicles = {}
        self.waiting_queue = []

    def park_vehicle(self, vehicle_type, number):

        if number in self.parked_vehicles:
            print("Vehicle already parked!")
            return

        if vehicle_type == "car":
            vehicle = Car(number)
        elif vehicle_type == "bike":
            vehicle = Bike(number)
        elif vehicle_type == "truck":
            vehicle = Truck(number)
        else:
            print("Invalid vehicle type!")
            return

        if len(self.parked_vehicles) < self.total_slots:
            self.parked_vehicles[number] = vehicle
            print("Vehicle Parked Successfully!")
            print("Entry Time:", vehicle.entry_time)
        else:
            self.waiting_queue.append((vehicle_type, number))
            print("Parking Full! Vehicle added to waiting queue.")

    def remove_vehicle(self, number):

        if number not in self.parked_vehicles:
            print("Vehicle not found in parking!")
            return

        vehicle = self.parked_vehicles.pop(number)
        exit_time = datetime.now()

        duration = exit_time - vehicle.entry_time
        hours = duration.total_seconds() / 3600

        charged_hours = math.ceil(hours)
        if charged_hours < 1:
            charged_hours = 1

        fee = vehicle.calculate_fee(charged_hours)

        print("\nVehicle Bill")
        print("Vehicle Number:", number)
        print("Entry Time:", vehicle.entry_time)
        print("Exit Time:", exit_time)
        print("Charged Hours:", charged_hours)
        print("Total Parking Charge: ₹", fee)

        if len(self.waiting_queue) > 0:
            next_vehicle = self.waiting_queue.pop(0)
            v_type, v_number = next_vehicle
            print("\nSlot Free! Parking next vehicle from queue:", v_number)
            self.park_vehicle(v_type, v_number)

    def show_status(self):
        print("\nParking Status")
        print("Total Slots:", self.total_slots)
        print("Occupied Slots:", len(self.parked_vehicles))
        print("Available Slots:", self.total_slots - len(self.parked_vehicles))
        print("Parked Vehicles:", list(self.parked_vehicles.keys()))
        print("Waiting Queue:", [v[1] for v in self.waiting_queue])

def main():
    total = int(input("Enter total parking slots: "))
    parking = ParkingSystem(total)

    while True:
        print("\nParking Management System")
        print("1. Park Vehicle")
        print("2. Remove Vehicle")
        print("3. Show Status")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            v_type = input("Enter vehicle type (car/bike/truck): ").lower()
            number = input("Enter vehicle number: ")
            parking.park_vehicle(v_type, number)

        elif choice == "2":
            number = input("Enter vehicle number to remove: ")
            parking.remove_vehicle(number)

        elif choice == "3":
            parking.show_status()

        elif choice == "4":
            print("Thank You!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
