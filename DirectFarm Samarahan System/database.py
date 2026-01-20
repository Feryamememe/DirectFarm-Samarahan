
USER_DB = {
    "luqman_farmer": {
        "password": "123", 
        "role": "farmer", 
        "name": "Luqman"
    },
    "fiqa_farmer": {
        "password": "123", 
        "role": "farmer", 
        "name": "Fiqa"
    },
   "mike_buyer": {
        "name": "Mike",
        "password": "123",
        "role": "buyer",
        "address": "Jln Datuk Mohd Musa, Kota Samarahan"
    },
    "sara_buyer": {
        "name": "Sara Ahmad",
        "password": "123",
        "role": "buyer",
        "address": "Desa Ilmu, Samarahan"
    },
    "ali_buyer": {
        "name": "Ali Bakar",
        "password": "123",
        "role": "buyer",
        "address": "UniGarden, Kota Samarahan"
    },

    "nurin_vc": {
        "password": "123", 
        "role": "village coordinator", 
        "name": "Nurin"
    },
    "far_driver": {
        "password": "123", 
        "role": "driver", 
        "name": "Farhan"
    },
    "ahmad_driver": {
        "password": "123", 
        "role": "driver", 
        "name": "Ahmad Bin Zaid"
    },
    "siti_driver": {
        "password": "123", 
        "role": "driver", 
        "name": "Siti Aminah"
    },
    
    "officer_jack": {
        "password": "123", 
        "role": "unimas officer", 
        "name": "Officer Jack"
    }
}

MARKETPLACE = [
    {
        "productID": "P-101", 
        "itemName": "Pineapple", 
        "price": 5.50, 
        "stock": 50, 
        "status": "Verified", 
        "farmer": "luqman_farmer"
    },
    {
        "productID": "P-102", 
        "itemName": "Bananas", 
        "price": 3.00, 
        "stock": 120, 
        "status": "Verified", 
        "farmer": "rara_farmer"
    },
    {
        "productID": "P-103", 
        "itemName": "Ginger", 
        "price": 12.00, 
        "stock": 15, 
        "status": "Verified", 
        "farmer": "nana_farmer"
    },
    {
        "productID": "P-104", 
        "itemName": "Sweet Corn", 
        "price": 2.50, 
        "stock": 80, 
        "status": "Verified", 
        "farmer": "jemah_farmer"
    },
    {
        "productID": "P-105", 
        "itemName": "Red Chili", 
        "price": 15.00, 
        "stock": 25, 
        "status": "Pending", 
        "farmer": "fiqa_farmer"
    }
]

# order dictionary to hold all orders
ORDERS = [
    {
        "orderID": "ORD-101",
        "buyer": "mike_buyer",
        "itemName": "Pineapple",
        "qty": 10,
        "status": "Pending",  
        "farmer": "luqman_farmer",
        "driver": None,
        "totalPay": 56.65
    },
    {
        "orderID": "ORD-102",
        "buyer": "mike_buyer",
        "itemName": "Pineapple",
        "qty": 5,
        "status": "Driver Assigned", # VC sees: "Out for Delivery"
        "farmer": "luqman_farmer",
        "driver": "far_driver",
        "totalPay": 28.32
    },
    {
        "orderID": "ORD-103",
        "buyer": "mike_buyer",
        "itemName": "Pineapple",
        "qty": 3,
        "status": "Delivered",       
        "farmer": "luqman_farmer",
        "driver": "far_driver",
        "totalPay": 16.99,
        "deliveryDistance": 12.0    
    }
]