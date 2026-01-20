# payment.py

class Payment:
    def __init__(self, gross_revenue):
        self.gross_revenue = float(gross_revenue)
        self.platform_fee_rate = 0.03  #3% standard fee

    def get_platform_fee(self):
        """Calculates the 3% platform commission"""
        return self.gross_revenue * self.platform_fee_rate

    def calculate_net_payout(self, delivery_fee, packing_fee=3.00):
        """
        Formula: Net = Gross - Platform Fee - Delivery Fee - Packing Fee
        """
        platform_fee = self.get_platform_fee()
        net = self.gross_revenue - platform_fee - float(delivery_fee) - float(packing_fee)
        return max(0, net)