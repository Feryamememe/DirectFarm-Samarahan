# order.py
class Order:
    def __init__(self, orderID, buyer, itemName, qty):
        self.orderID = orderID
        self.buyer = buyer
        self.itemName = itemName # Ensure this name matches buyer.py
        self.qty = qty
        self.status = "Pending"
        self.grossRevenue = 0.0
        self.platformFee = 0.0
        self.totalPay = 0.0
        self.farmer = ""
        self.deliveryFee = 0.0
        self.packingFee = 3.0
        self.netPayout = 0.0

    def to_dict(self):
        return self.__dict__