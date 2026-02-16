import time

class Vehicle:
    def __init__(self, number, v_type):
        self.number = number
        self.v_type = v_type
        self.entry_time = time.time()


class ParkingLot:
    def __init__(self, total_slots):
        self.total_slots = total_slots
        self.available_slots = total_slots
        self.parked_vehicles = {}
        self.total_earnings = 0

    def park_vehicle(self):
        if self.available_slots == 0:
            print("Parking Full!")
            return

        number = input("Enter Vehicle Number: ")

        if number in self.parked_vehicles:
            print("Vehicle already parked!")
            return

        v_type = input("Enter Vehicle Type (Bike/Car/Truck): ").capitalize()

        if v_type not in ["Bike", "Car", "Truck"]:
            print("Invalid Vehicle Type!")
            return

        vehicle = Vehicle(number, v_type)
        self.parked_vehicles[number] = vehicle
        self.available_slots -= 1

        print("Vehicle Parked Successfully!")

    def remove_vehicle(self):
        number = input("Enter Vehicle Number: ")

        if number not in self.parked_vehicles:
            print("Vehicle not found!")
            return

        vehicle = self.parked_vehicles[number]
        exit_time = time.time()

        duration_seconds = exit_time - vehicle.entry_time
        duration_hours = max(1, int(duration_seconds // 3600))

        rates = {"Bike": 10, "Car": 20, "Truck": 30}
        fee = duration_hours * rates[vehicle.v_type]

        self.total_earnings += fee

        del self.parked_vehicles[number]
        self.available_slots += 1

        print(f"Vehicle Removed. Parking Fee: ₹{fee}")

    def show_available_slots(self):
        print(f"Available Slots: {self.available_slots}/{self.total_slots}")

    def show_total_earnings(self):
        print(f"Total Earnings: ₹{self.total_earnings}")


def main():
    parking_lot = ParkingLot(10)

    while True:
        print("\n===== Smart Parking Lot System =====")
        print("1. Park Vehicle")
        print("2. Remove Vehicle")
        print("3. Show Available Slots")
        print("4. Show Total Earnings")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            parking_lot.park_vehicle()
        elif choice == "2":
            parking_lot.remove_vehicle()
        elif choice == "3":
            parking_lot.show_available_slots()
        elif choice == "4":
            parking_lot.show_total_earnings()
        elif choice == "5":
            print("Exiting System...")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()
