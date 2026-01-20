# farmer.py
from user import User
from produce import ProduceSubmission
from payment_statement import PaymentStatement 

class Farmer(User):
    def __init__(self, username, name="", password=""):
        super().__init__(username, name, password, role="farmer")
        self.produce_list = [] 

    def display_dashboard(self): 
        self.print_header(f"Farmer Portal: {self.name.upper()}")
        options = [
            "[1] Submit Produce", 
            "[2] View My Submissions", 
            "[3] View Settlement Statements", 
            "[4] Logout"
        ]
        self.print_box("Menu", options)

    def submit_produce(self, marketplace):
        self.print_header("SUBMIT PRODUCE")
        try:
            name_input = input("Produce Name: ")
            price = float(input("Price per kg (RM): "))
            qty = int(input("Qty (kg): "))
            
            new_produce = ProduceSubmission(
                productID=f"P-{len(marketplace)+101}", 
                itemName=name_input, 
                price=price, 
                stock=qty
            )

            produce_data = new_produce.to_dict()
            produce_data['farmer'] = self.username 
            produce_data['status'] = "Pending" 
            
            marketplace.append(produce_data)
            
            print(f"\n--> SUCCESS: {name_input} submitted successfully!")
            print(f"--> CURRENT STATUS: PENDING (Waiting for Coordinator verification)")

        except ValueError:
            print("\n--> ERROR: Invalid input. Please enter numbers for price and quantity.")
        
        input("\nPress Enter to continue...")

    def view_my_submissions(self, marketplace):
        self.print_header("MY PRODUCE SUBMISSIONS")
        my_items = [p for p in marketplace if p.get('farmer') == self.username]

        if not my_items:
            print(f"{'You have not submitted any produce yet.':^60}")
        else:
            print(f"{'ID':<10} | {'Item':<18} | {'Stock':<8} | {'Status'}")
            print("-" * 65)
            for p in my_items:
                display_status = p['status']
                if p.get('stock', 0) <= 0:
                    display_status = "Out of Stock"
                
                print(f"{p['productID']:<10} | {p['itemName']:<18} | {p['stock']:>4} kg | {display_status}")
        
        print("-" * 65)
        input("\nPress Enter to return...")

    def view_settlement_statements(self, orders_list):
        self.print_header("MY SETTLEMENT STATEMENTS")
        
        # finalized orders = farmer gets paid
        my_settlements = [o for o in orders_list if o.get('farmer') == self.username and o.get('status') == 'Finalized']

        if not my_settlements:
            print(f"{'No finalized settlements found yet.':^60}")
            input("\nPress Enter to return...")
            return
        
        #summary list
        print(f"{'OrderID':<10} | {'Item':<15} | {'Net Payout':<12} | {'Status'}")
        print("-" * 60)
        for o in my_settlements:
            payout = o.get('netPayout', 0.0)
            name = o.get('itemName', 'Unknown Item')
            print(f"{o['orderID']:<10} | {name:<15} | RM{payout:>9.2f} | {o['status']}")
        print("-" * 60)

        choice = input("\nEnter Order ID to view full receipt (or press Enter to go back): ").upper().strip()
        
        if choice:
            selected_order = next((o for o in my_settlements if o['orderID'] == choice), None)
            if selected_order:
                # same receipt logic the Officer uses for transparency
                PaymentStatement.generate_receipt(selected_order)
                input("\nPress Enter to return to list...")
            else:
                print("--> ERROR: Invalid Order ID or not finalized.")
                input("\nPress Enter to continue...")