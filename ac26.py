class Vehicle:
    def __init__(self, seating_capacity):
        self.seating_capacity = seating_capacity

    def fare(self):
        # Base fare: seating capacity × 100
        return self.seating_capacity * 100


class Bus(Vehicle):
    def fare(self):
        # Get base fare from Vehicle class
        base_fare = super().fare()
        # Add 10% maintenance charge
        total_fare = base_fare + (0.10 * base_fare)
        return total_fare


# Example usage
bus = Bus(50)
print("The total Bus Fare is:", bus.fare())