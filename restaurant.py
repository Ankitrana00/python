# menu of our restaurnt
menu = {
    'pizza':50,
    'burger':20,
    'roti':40,
    'sabzi':80,
}

#greet
print("welcome to our restaurant")
print("menu is as under ")
print("pizza': 50\nburger': 20\nroti': 40\nsabzi': 80")
order_total = 0

item1 = input("enter the order item: ")
if item1 in menu:
    order_total += menu[item1]
    print(f"your item {item1} is added to the order ")

else:
    print(f"ordered item {item1} is not available yet!")

another_order = input("do yo want to add another order item ?(yes/no)")
if another_order == "yes":
    item2 = input("enter the item name = ")
    if item2 in menu:
        order_total += menu[item2]
        print(f"item {item2} is added to the order")
    else:
        print(f"item {item2} not found ")

        print(f"your total amount of items \n pay {order_total}")



