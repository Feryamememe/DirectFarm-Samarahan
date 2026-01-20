# buyer.py
import time
from user import User
from order import Order 

class Buyer(User):
    def __init__(self, username, name, password, address="Not Set"):
        super().__init__(username, name, password, role="buyer")
        self.address = address 

    def display_dashboard(self):
        self.print_header(f"BUYER PORTAL: {self.name.upper()}")
        print(f"Current Address: {self.address}") 
        options = [
            "[1] View Marketplace", 
            "[2] Place Order", 
            "[3] Update Address", # modify functionality
            "[4] Cancel Pending Order",# delete functionality
            "[5] Check My Orders", 
            "[6] Logout"
        ]
        self.print_box("Buyer Menu", options)

    def view_market(self, marketplace):
        self.print_header("DIRECTFARM MARKETPLACE")
        print(f"{'productID':<10} | {'itemName':<20} | {'price/KG':<10} | {'stock'}")
        print("-" * 60)
        verified_items = [p for p in marketplace if p.get('status') == "Verified"]

        if not verified_items:
            print(f"{'No verified produce available.':^60}")
        else:
            for p in verified_items:
                stock_value = p.get('stock', 0)
                stock_display = "OUT OF STOCK" if stock_value <= 0 else f"{stock_value} kg"

                print(f"{p['productID']:<10} | {p['itemName']:<20} | RM{p['price']:>8.2f} | {stock_display}")
        
        print("-" * 60)
        input("\nPress Enter to return to portal...")

    def place_order(self, marketplace, orders_list):
        self.print_header("PLACE NEW ORDER")
        
        # 1. Determine the Next Unique ID Number
        if not orders_list:
            next_num = 101
        else:
            ids = [int(o['orderID'].split('-')[1]) for o in orders_list]
            next_num = max(ids) + 1
            
        pid = input("Enter Product ID to buy: ")
        
        # Search for the produce item
        item = next((p for p in marketplace if p["productID"] == pid and p.get('status') == "Verified"), None)
        
        if item:
            if item['stock'] <= 0:
                print(f"\n--> ERROR: {item['itemName']} is currently OUT OF STOCK.")
                input("\nPress Enter to continue...")
                return

            try:
                qty = int(input(f"Enter amount of {item['itemName']} (kg): "))
                if 0 < qty <= item['stock']:
                    # 2. Create the Order Object with the NEXT UNIQUE ID
                    new_order_obj = Order(
                        orderID=f"ORD-{next_num}",
                        buyer=self.username,
                        itemName=item['itemName'], 
                        qty=qty
                    )

                    # Calculations
                    gross = qty * item['price']
                    new_order_obj.grossRevenue = gross
                    new_order_obj.platformFee = 0.03 * gross
                    new_order_obj.totalPay = gross + new_order_obj.platformFee
                    new_order_obj.farmer = item.get('farmer') 
                    
                    # Update Stock and Database
                    item['stock'] -= qty 
                    orders_list.append(new_order_obj.to_dict()) 
                    
                    print(f"\nSUCCESS: Order {new_order_obj.orderID} placed.")
                else:
                    print("\nERROR: Invalid quantity or insufficient stock.")
            except ValueError:
                print("\nERROR: Please enter a whole number.")
        else:
            print("\nERROR: Product ID not found or not verified.")
        
        input("\nPress Enter to continue...")

    def modify_address(self, user_db):
        self.print_header("MODIFY DELIVERY ADDRESS")
        new_addr = input("Enter new delivery address: ").strip() 
    
        if new_addr:
            self.address = new_addr
            if self.username in user_db:
                user_db[self.username]["address"] = new_addr
            print(f"--> SUCCESS: Address updated to {self.address}")
        else:
            print("--> ERROR: Address cannot be empty.")
        input("\nPress Enter to return...")

    def cancel_order(self, orders_list):
        """Implementation of Delete Functionality"""
        self.print_header("CANCEL PENDING ORDER")
        #filter only pending orders
        my_pending = [o for o in orders_list if o.get("buyer") == self.username and o.get("status") == "Pending"]
        
        if not my_pending:
            print("You have no pending orders to cancel.")
            input("\nPress Enter to return...")
            return

        print(f"{'OrderID':<10} | {'Item':<15} | {'Qty':<5} | {'Status'}")
        print("-" * 50)
        for o in my_pending:
            print(f"{o['orderID']:<10} | {o['itemName']:<15} | {o['qty']:<5} | {o['status']}")
        
        oid = input("\nEnter Order ID to cancel (or press Enter to go back): ").upper().strip()
        
        if not oid: return

        # Search and Delete logic
        for i, order in enumerate(orders_list):
            if order.get("orderID") == oid and order.get("buyer") == self.username:
                if order.get("status") == "Pending":
                    orders_list.pop(i)
                    print(f"--> SUCCESS: Order {oid} has been deleted.")
                    input("\nPress Enter to return...")
                    return
                else:
                    print(f"--> ERROR: Cannot delete. Status is already '{order.get('status')}'.")
                    input("\nPress Enter to return...")
                    return

        print("--> ERROR: Order ID not found in your pending list.")
        input("\nPress Enter to return...")

    def check_my_orders(self, orders_list):
        self.print_header("MY ORDER HISTORY")
        my_orders = [o for o in orders_list if o.get("buyer") == self.username]

        if not my_orders:
            print(f"{'You have no orders yet.':^60}")
        else:
            print(f"{'OrderID':<10} | {'Item':<15} | {'Qty':<5} | {'Total Pay':<10} | {'Status'}")
            print("-" * 65)
            for o in my_orders:
                print(f"{o['orderID']:<10} | {o['itemName']:<15} | {o['qty']:<5} | RM{o['totalPay']:>8.2f} | {o['status']}")
        
        print("-" * 65)
        input("\nPress Enter to return to portal...")