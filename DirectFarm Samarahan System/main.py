# main.py
from manage_data import save_data, load_data
from database import USER_DB, MARKETPLACE, ORDERS
from user import User
from farmer import Farmer
from buyer import Buyer
from coordinator import VillageCoordinator
from driver import Driver
from unimas_officer import UNIMASOfficer

def login_wrapper():
    """Handles secure access to the matching hub"""
    User.print_header("System Login")
    username = input("Username: ")
    password = input("Password: ")

    if username in USER_DB:
        data = USER_DB[username]
        if data["password"] == password:
            role = data["role"]
            name = data["name"]
            address = data.get("address", "Not Set")

            if role == "farmer":
                return Farmer(username, name, password)
            elif role == "buyer":
                return Buyer(username, name, password, address)
            elif role == "village coordinator":
                return VillageCoordinator(username, name, password)
            elif role == "driver":
                return Driver(username, name, password)
            elif role == "unimas officer":
                return UNIMASOfficer(username, name, password)

    print("\n--> ERROR: Invalid username or password.")
    return None

def main():
    """Main execution loop to eliminate middleman manual processes"""

    current_market = load_data("marketplace.json", MARKETPLACE)
    current_orders = load_data("orders.json", ORDERS)

    while True:
        User.print_header("DirectFarm Samarahan")
        print(f"{'[1] Register New User':<30} {'[2] Login to Portal':<30}")
        print(f"{'[3] Exit System':<30}")
        print("-" * 60)

        choice = input("Select Option: ")

        if choice == '1':
            User.register(USER_DB)

        elif choice == '2':
            user_obj = login_wrapper()

            if user_obj:
                while True:    
                    user_obj.display_dashboard()
                    op = input("Enter Choice: ")

                    # -------- FARMER PORTAL --------
                    if isinstance(user_obj, Farmer):
                        if op == '1':
                            user_obj.submit_produce(current_market)
                            save_data("marketplace.json", current_market)
                        elif op == '2':
                            user_obj.view_my_submissions(current_market)
                        elif op == '3':
                            user_obj.view_settlement_statements(current_orders)
                        elif op == '4':
                            break

                   # -------- BUYER PORTAL --------
                    elif isinstance(user_obj, Buyer):
                        if op == '1':
                                user_obj.view_market(current_market)
                        elif op == '2':
                            user_obj.place_order(current_market, current_orders)
                            save_data("orders.json", current_orders) 
                        elif op == '3':
                            user_obj.modify_address(USER_DB)
                        elif op == '4':
                            user_obj.cancel_order(current_orders)
                            save_data("orders.json", current_orders)
                        elif op == '5':
                            user_obj.check_my_orders(current_orders)
                        elif op == '6':
                            break

                    # -------- VILLAGE COORDINATOR --------
                    elif isinstance(user_obj, VillageCoordinator):
                        if op == '1':
                            user_obj.verifyProduce(current_market)
                            save_data("marketplace.json", current_market)
                        elif op == '2':
                            user_obj.view_all_produce_submissions(current_market)
                        elif op == '3':
                            user_obj.assign_driver(USER_DB, current_orders)
                            save_data("orders.json", current_orders)
                        elif op == '4':
                            break
                    
                    # -------- DRIVER PORTAL --------
                    elif isinstance(user_obj, Driver):
                        if op == '1':
                            user_obj.view_assigned_orders(current_orders)
                        elif op == '2':
                            user_obj.update_delivery_status(current_orders) 
                            save_data("orders.json", current_orders)
                        elif op == '3':
                            break

                    # -------- UNIMAS OFFICER --------
                    elif isinstance(user_obj, UNIMASOfficer):
                        if op == '1':
                            user_obj.view_ready_orders(current_orders)
                        elif op == '2':
                            user_obj.calculate_carbon_emission(current_orders)
                            # CRITICAL: Save after calculation so status and carbonData persist
                            save_data("orders.json", current_orders)
                        elif op == '3':
                            # Call the Global Report method
                            user_obj.view_total_sustainability_report(current_orders)
                        elif op == '4':
                            break

        elif choice == '3':
            print("\nShutting down. System Secured.")
            break

if __name__ == "__main__":
    main()