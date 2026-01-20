# coordinator.py
from user import User

class VillageCoordinator(User):
    def __init__(self, username, name, password):
        super().__init__(username, name, password, role="village coordinator")
        self.assignedVillage = "Samarahan"
        self.pendingSubmission = [] 

    def display_dashboard(self):
        self.print_header(f"COORDINATOR PORTAL: {self.name}")
        options = [
            "[1] Verify Produce Submissions", 
            "[2] View All Produce Submissions", 
            "[3] Assign Driver", 
            "[4] Logout"
        ]
        self.print_box("Coordinator Menu", options)

    def verifyProduce(self, marketplace):
        """Logic to verify farmer produce submissions (from UML)"""
        self.print_header("VERIFY PRODUCE SUBMISSIONS")
        
        # waiting for V.coor approval
        pending_items = [p for p in marketplace if p.get('status') == "Pending"]

        if not pending_items:
            print(f"{'No produce waiting for verification.':^60}")
        else:
            print(f"{'ID':<10} | {'Item':<18} | {'Farmer':<12} | {'Qty'}")
            print("-" * 60)
            for p in pending_items:
                print(f"{p['productID']:<10} | {p['itemName']:<18} | {p['farmer']:<12} | {p['stock']}kg")
            
            pid = input("\nEnter Product ID to Verify: ").upper()
            item = next((p for p in pending_items if p['productID'] == pid), None)
            
            if item:
                # pending to Verified = appears in marketplace
                item['status'] = "Verified"
                print(f"--> SUCCESS: {item['itemName']} is now Verified!")
            else:
                print("--> ERROR: Invalid Product ID.")
        
        input("\nPress Enter to return...")

    def view_all_produce_submissions(self, marketplace):
        self.print_header("ALL PRODUCE SUBMISSIONS")
        
        if not marketplace:
            print(f"{'No produce submissions found in the system.':^60}")
        else:
            print(f"{'ID':<8} | {'Item':<15} | {'Farmer':<12} | {'Status'}")
            print("-" * 60)
            for p in marketplace:
                print(f"{p['productID']:<8} | {p['itemName']:<15} | {p['farmer']:<12} | {p['status']}")
        
        print("-" * 60)
        input("\nPress Enter to return...")

    def assign_driver(self, user_db, orders_list):
        self.print_header("LOGISTICS MANAGEMENT: ASSIGN DRIVER")
        
        if not orders_list:
            print(f"{'No orders found in the system.':^60}")
            input("\nPress Enter to return...")
            return
        else:
            print(f"{'OrderID':<10} | {'Item':<15} | {'Driver':<12} | {'Delivery Status'}")
            print("-" * 75)
            
            status_map = {
                "Pending": "Waiting for Assigned",
                "Driver Assigned": "Out for Delivery",
                "Delivered": "Delivered Successfully",
                "Finalized": "Delivered (Paid)"
            }

            for o in orders_list:
                display_status = status_map.get(o.get('status'), o.get('status'))
                driver_name = o.get('driver') if o.get('driver') else 'Unassigned'
                print(f"{o['orderID']:<10} | {o['itemName']:<15} | {driver_name:<12} | {display_status}")
        
        print("-" * 75)

        # finding pending order in order to assign driver
        pending_orders = [o for o in orders_list if o.get('status') == "Pending"]

        if not pending_orders:
            print("\nNo orders are currently 'Waiting for Assigned'.")
            input("\nPress Enter to return...")
            return
        
        oid = input("\nEnter Order ID to assign a driver: ").upper()
        order = next((o for o in pending_orders if o["orderID"] == oid), None)

        if order:
            # get list of drivers from user_db
            drivers = [u for u, data in user_db.items() if data["role"] == "driver"]
            
            if not drivers:
                print("--> ERROR: No drivers found in database!")
            else:
                print("\nAvailable Drivers:")
                for idx, d in enumerate(drivers):
                    print(f"[{idx+1}] {user_db[d]['name']} ({d})")
                
                try:
                    choice = int(input("\nSelect Driver Number: ")) - 1
                    if 0 <= choice < len(drivers):
                        selected_driver = drivers[choice]
                        order['driver'] = selected_driver
                        order['status'] = "Driver Assigned" # will change to Out for Delivery when driver updates
                        print(f"--> SUCCESS: {selected_driver} assigned to {oid}!")
                    else:
                        print("--> ERROR: Invalid selection.")
                except ValueError:
                    print("--> ERROR: Please enter a valid number.")
        else:
            print("--> ERROR: Order ID not found or already assigned.")
        
        input("\nPress Enter to return...")