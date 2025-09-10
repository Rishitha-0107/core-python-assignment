def calculate_total(ct):
    if not ct: 
        return 0
    tot=sum(ct.values())
    if len(ct)>5:
        tot-=tot* 0.10
    return tot
if __name__ == "__main__":
    items={}
    n=int(input("Enter no of items: "))
    if n==0:
        print("Cart is empty")
    else:
        for i in range(n):
            item, price=input(f"Enter item-{i+1} and price separated by space: ").split()
            items[item]=float(price)
        total_price=calculate_total(items)
        print("Total Price:",int(total_price))
