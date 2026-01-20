# transport_record.py

class TransportRecord:
    def __init__(self, tripID, totalTripWeight, tripCost):
        self.tripID = tripID
        self.totalTripWeight = totalTripWeight # total weight of all produce in the trip 
        self.tripCost = tripCost # total expense for the driver 

    def calculate_share(self, farmerWeight):
        """
        Formula: Share = (FarmerWeight / TotalTripWeight) x TripCost
        [cite: 60]
        """
        if self.totalTripWeight == 0:
            return 0
        return (farmerWeight / self.totalTripWeight) * self.tripCost