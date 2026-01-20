# payment_statement.py

class PaymentStatement:
    @staticmethod
    def generate_receipt(order):
        print("\n" + "="*50)
        print(f"{'DIRECTFARM SETTLEMENT STATEMENT':^50}")
        print("="*50)

        print(f"Order ID:    {order.get('orderID')}")
        print(f"Farmer:      {order.get('farmer')}")
        print(f"Produce:     {order.get('itemName', 'N/A')}") 
        print(f"Quantity:    {order.get('qty', 0)} kg")
        print("-" * 50)
        
        gross_display = order.get('grossRevenue', order.get('totalPay', 0.0))
        
        print(f"Gross Revenue:    RM {gross_display:>10.2f}")
        print(f"Platform Fee (3%): RM {order.get('platformFee', 0.0):>10.2f}")
        print(f"Packing Fee:      RM {order.get('packingFee', 0.0):>10.2f}")
        print(f"Delivery Fee:     RM {order.get('deliveryFee', 0.0):>10.2f}")
        print("-" * 50)
        print(f"NET PAYOUT:       RM {order.get('netPayout', 0.0):>10.2f}")
        print("-" * 50)
        
        carbon = order.get('carbonData', 0.0)
        print(f"Carbon Footprint: {carbon:.2f} kg CO2") 
        print("="*50) 
        
        input("\nPress Enter to return...")