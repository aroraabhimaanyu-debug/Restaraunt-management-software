# customer module 
import pickle

MENU_FILE = 'menu.bin'
CUSTOMER_FILE = 'customers.bin'

def load_menu():
    try:
        with open(MENU_FILE, 'rb') as file:
            menu = pickle.load(file)
    except FileNotFoundError:
        menu = {}
    return menu

def save_customers(customers):
    with open(CUSTOMER_FILE, 'wb') as file:
        pickle.dump(customers, file)

def load_customers():
    try:
        with open(CUSTOMER_FILE, 'rb') as file:
            customers = pickle.load(file)
    except FileNotFoundError:
        customers = []
    return customers

def display_menu(menu):
    print("\n...Speedy Pizzaz...")
    print("..... Menu.....")
    for item, price in menu.items():
        print(f"{item}: ₹{price:.2f}")
    print()

def take_order(tables, menu):
    table_number = int(input("Enter table number: "))
    if table_number not in tables:
        tables[table_number] = []
    while True:
        item = input("Enter Item (type 'GO' to place): ")
        if item.lower() == 'go':
            break
        if item in menu:
            tables[table_number].append(item)
        else:
            print("Please choose item from menu")

def generate_bill(tables, menu, customers):
    table_number = int(input("Enter table number: "))
    if table_number in tables and tables[table_number]:
        total = 0
        print("\n... Bill...")
        for item in tables[table_number]:
            price = menu[item]
            total += price
            print(f"{item}: ₹{price:.2f}")
        print(f"Total: ₹{total:.2f}")
        
        customer_name = input("Enter customer's name: ")
        customers.append((customer_name, total))
        save_customers(customers)

        tables[table_number] = []  
    else:
        print("No orders for this table.")

def maincustom():
    menu = load_menu()
    customers = load_customers()
    tables = {}  

    while True:
        print("\n")
        print('.'*5, 'Speedy Pizzaz', '.'*5)
        print("1. Display Menu")
        print("2. Place Order")
        print("3. Get Bill")
        print("4. Exit")

        choice = input("Enter Choice: ")

        if choice == '1':
            display_menu(menu)
        elif choice == '2':
            take_order(tables, menu)
        elif choice == '3':
            generate_bill(tables, menu, customers)
        elif choice == '4':
            break
        else:
            print("Please choose from the following options")


maincustom()





        
        
    
