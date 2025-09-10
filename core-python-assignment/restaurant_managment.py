def add_item(menu,item):
    if item not in menu:
        menu.append(item)
    return menu
def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in the menu")
    return menu
def check_item(menu, item):
    if item in menu:
        return f"{item} is available"
    else:
        return f"{item} is not available"
# -------- Main Execution --------
if __name__ == "__main__":
    n=int(input("Enter number of initial menu items: "))
    menu=[]
    for i in range(n):
        item=input(f"Enter menu item-{i+1}: ")
        menu.append(item)
    add_item=input("Enter an item to add: ")
    remove_item=input("Enter an item to remove: ")
    check_item=input("Enter an item to check availability: ")
    menu=add_item(menu, add_item)
    menu=remove_item(menu, remove_item)
    availability=check_item(menu, check_item)
    print("Updated menu:", menu)
    print("Availability:", availability)
