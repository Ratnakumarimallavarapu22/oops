class vehicle:
    def __init__(self, vehicle_number,owner_name, parking_hours):
        self.vehicle_number = vehicle_number
        self.owner_name = owner_name
        self.parking_hours = parking_hours
    def calculate_bill(self):
        return 0
class car(vehicle):
    def calculate_bill(self):
        return self.parking_hours * 30
class bike(vehicle):
    def calculate_bill(self):
        return self.parking_hours * 15
class truck(vehicle):
    def calculate_bill(self):
        return self.parking_hours * 50
n = int(input())
vehicle = []

for _ in range(n):
    v_type, v_no, owner, hours = input().split()
    hours = int(hours)
    if v_type.lower() == "car":
        vehicle.append(car(v_no,owner, hours))
    elif v_type.lower() == "bike":
        vehicle.append(bike(v_no, owner, hours))
    elif v_type.lower() == "truck":
        vehicle.append(truck(v_no, owner, hours))
total_revenue = 0
highest_vehicle = None
highest_bill = 0
print("individual parking bills:")
for v in vehicle:
    bill = v.calculate_bill()
    total_revenue += bill
    print(f"{v.vehicle_number}{v.owner_name}bill: rupees{bill}")
    if bill > highest_bill:
        highest_bill = bill
        highest_vehicle = v
print(f"Total Revenue: ₹{total_revenue}")
print(f"Highest Bill Vehicle: {highest_vehicle.vehicle_number} ({highest_vehicle.owner_name}) - ₹{highest_bill}")
