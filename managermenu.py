#manager module


import pickle
CUSTOMER_FILE = 'customers.bin'
MENU_FILE='menu.bin'


def load_menu():
    try:
        with open(MENU_FILE, 'rb') as file:
            menu = pickle.load(file)
    except FileNotFoundError:
        menu = {}
    return menu
def load_customers():
    try:
        with open(CUSTOMER_FILE, 'rb') as file:
            customers = pickle.load(file)
    except FileNotFoundError:
        customers = []
    return customers
def display_customers(customers):
    print("\n--- Customer Records ---")
    for name, bill in customers:
        print(f"Customer: {name}, Bill: ₹{bill:.2f}")
    print()

def save_menu(menu):
    with open(MENU_FILE, 'wb') as file:
        pickle.dump(menu, file)
        
def add_menu_item(menu):
    item = input("Enter the name of the new menu item: ")
    price = float(input(f"Enter the price for {item}: "))
    menu[item] = price
    save_menu(menu)
    print(f"{item} added to the menu.")
def remove_menu_item(menu):
    item = input("Enter the name of the menu item to remove: ")
    if item in menu:
        del menu[item]
        save_menu(menu)
        print(f"{item} removed from the menu.")
    else:
        print("Item not found in the menu!")
def display_menu(menu):
    print("\n--- Menu ---")
    for item, price in menu.items():
        print(f"{item}: ₹{price:.2f}")
    print()

def mainmang() :
    while True :
     
        menu=load_menu()
        customers=load_customers()
        print('.'*5,'Speedy pizzaz','.'*5)
        print("1.Display Menu")
        print("2.Add Item")
        print("3.Remove Item")
        print("4.Display Record")
        print("5.Exit")
        y=int(input("Enter Choice :"))
        
        if y==1 :
                display_menu(menu)
        elif y==2 :
                add_menu_item(menu)
        elif y==3 :
                remove_menu_item(menu)
        elif y==4 :
                display_customers(customers)
        elif y==5:
             break
        else :
            print("Please choose from the following options")
            
             
            
              
mainmang()
