#main menu page
# menu is saved in "menu.bin"
#customer data and bill is saved in "bill.bin"
import pickle

def main() :

    while True :
        print("1.Customer page")
        print("2.Manager page")
        x=int(input("Enter Option"))
        if x==1 :
            import customermenu
        elif x==2 :
            import managermenu
        else :
            print("Enter valid option")
main()






