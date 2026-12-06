print("=== Grocery Billing Queue ===\n")

low_price_items = 0
high_price_items = 0
medium_price_items = 0
customers_served = 0
total_sales = 0
billing = True

while billing:
    name = input("Enter customer name: ")
    item_count = int(input(f"Hello {name}! How many items are you buying?: "))
    if item_count <= 0:
        print("Invalid count. Please enter a positive number.\n")
        continue
    customer_total = 0 
    item_number = 1
    while item_number <= item_count:
        item_name = input(f"Enter name of item {item_number}: ")
        price = int(input(f"Enter price of {item_name}: "))
        quantity = int(input(f"Enter quantity the amount of {item_name}: "))
        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity. Please enter again.")
            continue
        item_total = price * quantity
        print(f"{item_name}: {quantity} x {price} = {item_total}")
        customer_total += item_total
        if price < 50:
            low_price_items += quantity
        elif price <= 100:
            medium_price_items += quantity
        else:
            high_price_items += quantity
        item_number += 1
    customers_served += 1
    total_sales += customer_total

    print(f"\nTotal bill for {name}: {customer_total}")
    next_customer = input("Next customer? (yes/no): ").lower()
    if next_customer != "yes":
        billing = False


print("\n===Grocery Category Report===")
for sloth in range(1, 4):
    if sloth == 1:
        label, total = "Low Price Items", low_price_items
    elif sloth == 2:
        label, total = "Medium Price Items", medium_price_items
    else:
        label, total = "High Price Items", high_price_items

    if total > 0:
        print(f"{label}: {total}",end="")
        for item in range(total):
            print("*", end="")
        print()
        