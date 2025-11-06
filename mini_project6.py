# CAFE MANAGEMENT SYSTEM
# define the menu of cafe
menu={
    'Soup':90,
    'Pizza':150,
    'Pasta':170,
    'Burger':100,
    'Cold Coffee':80,
    'Mojito':80,
    'Noodles':140,
}
#greet
print("Welcome to our Cafe")
print("Soup:Rs90\nPizza:Rs150\nPasta:Rs170\nBurger:Rs100\nCold Coffee:Rs80\nMojito:Rs80\nNoodles:Rs140")

#Customers order

order_total=0

item_1=input("Enter the name of the dish you want to order=")
if item_1 in menu:
    order_total+=menu[item_1]
    print(f"Your item {item_1} has been added to your order")

else:
    print(f"Ordered item {item_1} is not available yet!")

another_order=input("Do you want to add another item?(Yes/No) ")

if another_order=="Yes":
    item_2=input("Enter the name of the second dish=")
    if item_2 in menu:
         order_total+=menu[item_2]
         print(f"Your item {item_2} has been added to your order")
    else:
        print(f"Ordered item {item_2} is not available yet!")
print(f"The total amount of dish to pay is {order_total} ")
        
    





