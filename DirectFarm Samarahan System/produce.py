# produce.py

class ProduceSubmission:
    def __init__(self, productID, itemName, price, stock):
        # Attributes matching your UML Class Diagram
        self.productID = productID
        self.itemName = itemName
        self.price = price
        self.stock = stock
        self.status = "Available"

    def verify(self):
        """Standardized verification logic"""
        # Returns True if stock is positive
        return self.stock > 0

    def to_dict(self):
        """Converts object to dictionary for database storage"""
        return self.__dict__