class User:
    def __init__(self, username, name="", password="", role=""):
        self.username = username
        self.name = name
        self.password = password
        self.role = role

    @staticmethod
    def print_header(title):
        """Align all header for all subclasses"""
        width = 50
        print("\n" + "=" * width)
        print(f"{title.upper():^{width}}")
        print("=" * width)

    @staticmethod
    def register(user_db):
        User.print_header("User Registration")
        
        print("Select Your Role:")
        print("[1] Farmer\n[2] Buyer\n[3] Village Coordinator\n[4] Driver\n[5] UNIMAS Officer")
        r_choice = input("Enter choice: ")
        
        roles = {
            "1": "farmer", 
            "2": "buyer", 
            "3": "village coordinator", 
            "4": "driver", 
            "5": "unimas officer"
        }
        role = roles.get(r_choice)
        
        if not role:
            print("--> ERROR: Invalid role selection. Registration failed.")
            input("\nPress Enter to return...")
            return None
        
        new_user = input("Enter username: ").strip()
        
        if new_user in user_db:
            print(f"--> ERROR: Username '{new_user}' is already taken.")
            input("\nPress Enter to return...")
            return None
            
        new_pass = input("Enter password: ")
        new_name = input("Enter your full name: ")
    
        user_data = {
            "password": new_pass, 
            "role": role, 
            "name": new_name if new_name else new_user
        }
        
        if role == "buyer":
            user_data["address"] = "Not Set"
        user_db[new_user] = user_data
        
        print(f"--> SUCCESS: Registered {new_user} as {role.upper()}!")
        input("\nPress Enter to return to main menu...")

    def login(self, password_attempts=3):
        User.print_header(f"LOGIN: {self.username}") 
        
        for attempt in range(password_attempts):
            remaining = password_attempts - attempt - 1
            entered_pass = input(f"Enter password (Attempts left: {remaining + 1}): ")
            
            if entered_pass == self.password:
                print(f"\n[!] Login successful! Welcome back, {self.name}.")
                return True
            else:
                if remaining > 0:
                    print(f"--> Incorrect. Please try again.")
                else:
                    print("\n--> ERROR: Too many failed attempts. Access Locked.")
        
        return False
            
    def print_box(self, title, options):
        width = 45
        print("\n+" + "-" * width + "+")
        print(f"| {title.upper():^{width-2}} |")
        print("+" + "-" * width + "+")
        for opt in options:
            print(f"| {opt:<{width-2}} |")
        print("+" + "-" * width + "+")