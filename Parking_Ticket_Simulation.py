from parked_car import ParkedCar
from parking_meter import ParkingMeter
from police_officer import PoliceOfficer

def run_scenarios():
    # Scenario 1: Legally parked
    car1 = ParkedCar("Toyota", "Camry", "Red", "XYZ123", 30)
    meter1 = ParkingMeter(40)
    officer1 = PoliceOfficer("John Doe", "5678")
    ticket1 = officer1.inspect_car(car1, meter1)
    print("Scenario 1:")
    print(ticket1 if ticket1 else "No ticket issued. Car is legally parked.\n")

    # Scenario 2: Illegally parked (<1 hour over)
    car2 = ParkedCar("Honda", "Accord", "Blue", "ABC987", 70)
    meter2 = ParkingMeter(60)
    officer2 = PoliceOfficer("Jane Smith", "1234")
    ticket2 = officer2.inspect_car(car2, meter2)
    print("Scenario 2:")
    print(ticket2 if ticket2 else "No ticket issued.\n")

    # Scenario 3: Illegally parked (multiple hours over)
    car3 = ParkedCar("Ford", "Mustang", "Black", "LMN456", 190)
    meter3 = ParkingMeter(60)
    officer3 = PoliceOfficer("James Brown", "4321")
    ticket3 = officer3.inspect_car(car3, meter3)
    print("Scenario 3:")
    print(ticket3 if ticket3 else "No ticket issued.\n")

    # Scenario 4: Multiple cars
    officer4 = PoliceOfficer("Sarah Green", "9999")
    cars = [
        ParkedCar("Nissan", "Altima", "White", "JKL321", 60),
        ParkedCar("Chevy", "Malibu", "Silver", "QWE789", 80),
        ParkedCar("BMW", "X5", "Black", "BMW999", 500),
        ParkedCar("Mazda", "3", "Blue", "MAZ321", 45),
    ]
    meters = [
        ParkingMeter(60),
        ParkingMeter(60),
        ParkingMeter(60),
        ParkingMeter(60),
    ]

    print("Scenario 4:")
    for car, meter in zip(cars, meters):
        ticket = officer4.inspect_car(car, meter)
        print(ticket if ticket else f"No ticket issued for {car}.\n")

if __name__ == "__main__":
    run_scenarios()
