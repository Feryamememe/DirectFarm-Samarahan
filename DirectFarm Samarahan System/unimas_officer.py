from user import User
from carbon_emission import CarbonEmission 
from payment import Payment 
from payment_statement import PaymentStatement 

class UNIMASOfficer(User):
    def __init__(self, username, name, password):
        super().__init__(username, name, password, role="unimas officer")

    def display_dashboard(self):
        self.print_header(f"OFFICER PORTAL: {self.name.upper()}")
        options = [
            "[1] View Ready Orders", 
            "[2] Finalize Settlement", 
            "[3] View Global Sustainability Report",
            "[4] Logout"
        ]
        self.print_box("Officer Menu", options)

    def view_ready_orders(self, orders_list):
        self.print_header("SUSTAINABILITY TRACKING")
        ready = [o for o in orders_list if o.get("status") == "Delivered"]
        
        if not ready:
            print(f"{'No orders waiting for carbon tracking.':^60}")
        else:
            print(f"{'orderID':<12} | {'Item':<15} | {'Distance'}")
            print("-" * 60)
            for o in ready:
                dist = o.get('distance', "Not Set")
                print(f"{o['orderID']:<12} | {o['itemName']:<15} | {dist} km")
        
        input("\nPress Enter to return...")

    def calculate_carbon_emission(self, orders_list):
        self.print_header("FINAL SETTLEMENT & CARBON")
        ready = [o for o in orders_list if o.get("status") == "Delivered"]
        
        if not ready:
            print("No orders ready for finalization.")
            input("\nPress Enter...")
            return

        print(f"Ready IDs: {[o['orderID'] for o in ready]}")
        oid = input("\nEnter Order ID to Finalize: ").upper().strip()
        order = next((o for o in ready if o["orderID"] == oid), None)
        
        if order:
            try:
                # Carbon Calculation 
                dist = float(order.get('distance', 0))
                ce = CarbonEmission.get_co2_impact(dist)
                order['carbonData'] = ce
                gross = float(order.get('grossRevenue', order.get('totalPay', 0)))
                order['grossRevenue'] = gross 
                
                pay_logic = Payment(gross)
                order['platformFee'] = pay_logic.get_platform_fee()
                order['packingFee'] = 3.00
                d_fee = float(order.get('deliveryFee', 0))
                order['netPayout'] = pay_logic.calculate_net_payout(d_fee, order['packingFee'])
                order['status'] = "Finalized"
                
                print(f"\n--> SUCCESS: {oid} has been Finalized.")
                PaymentStatement.generate_receipt(order)

            except Exception as e:
                print(f"--> ERROR during calculation: {e}")
        else:
            print("--> ERROR: Invalid Order ID.")
        
        input("\nPress Enter to continue...")

    def view_total_sustainability_report(self, orders_list):
        self.print_header("GLOBAL SUSTAINABILITY REPORT")
        
        finalized = [o for o in orders_list if o.get('status') == "Finalized"]
        
        if not finalized:
            print(f"{'No finalized data available yet.':^60}")
        else:
            total_dist = sum(float(o.get('distance', 0)) for o in finalized)
            total_carbon = sum(float(o.get('carbonData', 0)) for o in finalized)
            total_qty = sum(int(o.get('qty', 0)) for o in finalized)
            
            print(f"{'Total Trips Finalized:':<25} {len(finalized)}")
            print(f"{'Total Distance Covered:':<25} {total_dist:.2f} km")
            print(f"{'Total Carbon Impact:':<25} {total_carbon:.2f} kg CO2")
            print(f"{'Total Produce Volume:':<25} {total_qty} kg")
            print("-" * 50)
            
            if len(finalized) > 0:
                avg = total_carbon / len(finalized)
                print(f"{'Average Carbon/Trip:':<25} {avg:.2f} kg CO2")

        print("-" * 50)
        input("\nPress Enter to return...")