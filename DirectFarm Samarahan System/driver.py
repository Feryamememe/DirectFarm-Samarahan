# driver.py
from user import User

class Driver(User):
    def __init__(self, username, name, password):
        super().__init__(username, name, password, role="driver")

    def display_dashboard(self):
        self.print_header(f"DRIVER PORTAL: {self.name.upper()}")
        options = [
            "[1] View Assigned Orders", 
            "[2] Update Delivery Status", 
            "[3] Logout"
        ]
        self.print_box("Driver Menu", options)

    def view_assigned_orders(self, orders_list):
        self.print_header("MY ASSIGNED ORDERS")
        my_orders = [o for o in orders_list if o.get('driver') == self.username]

        if not my_orders:
            print(f"{'No orders currently assigned to you.':^60}")
        else:
            print(f"{'OrderID':<10} | {'Item':<15} | {'Buyer':<12} | {'Status'}")
            print("-" * 60)
            for o in my_orders:
                status_label = "Out for Delivery" if o['status'] == "Driver Assigned" else o['status']
                print(f"{o['orderID']:<10} | {o['itemName']:<15} | {o['buyer']:<12} | {status_label}")
        
        print("-" * 60)
        input("\nPress Enter to return...")

    def update_delivery_status(self, orders_list):
        self.print_header("UPDATE DELIVERY STATUS")
        my_active = [o for o in orders_list if o.get('driver') == self.username and o.get('status') == "Driver Assigned"]

        if not my_active:
            print("You have no active deliveries to update.")
            input("\nPress Enter...")
            return

        for o in my_active:
            print(f"ID: {o['orderID']} | Item: {o['itemName']} | Buyer: {o['buyer']}")

        oid = input("\nEnter Order ID to update: ").upper()
        
        found = False
        for order in orders_list:
            if order.get('orderID') == oid and order.get('driver') == self.username:
                found = True
                confirm = input(f"Confirm delivery for {oid}? (y/n): ").lower()
                
                if confirm == 'y':
                    try:
                        dist_input = input(f"Enter delivery distance (km): ")
                        distance = float(dist_input)
                        
                        if distance > 0:
                            order['distance'] = distance
                            order['status'] = "Delivered"
                            
                            print(f"\n--> SUCCESS: Database updated for {oid}.")
                            print(f"--> Status: DELIVERED | Distance: {distance}km")
                        else:
                            print("--> ERROR: Distance must be positive.")
                    except ValueError:
                        print("--> ERROR: Invalid numeric value for distance.")
                else:
                    print("--> Update cancelled.")
                break 
        
        if not found:
            print("--> ERROR: Order ID not found in your active list.")
        
        input("\nPress Enter to return...")