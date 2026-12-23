
print("=== Grocery Billing Queue ===\n")

# ---------- PART 1: the five counters ----------
low_price_items = 0
medium_price_items = 0
high_price_items = 0

customers_served = 0
total_sales = 0

billing = True


# ---------- PART 2: the OUTER while loop ----------
while billing:
    customer_name = input("Enter customer's name: ")
    item_count = int(input("How many items are they buying? "))


    # ---------- PART 3: continue on a bad item count ----------
    if item_count <= 0:
        print("Invalid item count. Please try again.")
        continue


    # ---------- PART 4: the INNER while loop ----------
    customer_total = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input("Enter item name: ")
        price = int(input("Enter item price: "))
        quantity = int(input("Enter quantity: "))


        # ---------- PART 5: item total and price band ----------
        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity. Try again.")
            continue

        item_total = price * quantity

        print(item_name, ":", quantity, "x", price, "=", item_total)

        customer_total += item_total

        if price < 50:
            low_price_items += quantity
        elif price <= 100:
            medium_price_items += quantity
        else:
            high_price_items += quantity

        item_number += 1


    # ---------- PART 6: finish the customer ----------
    customers_served += 1
    total_sales += customer_total

    print(customer_name, "'s total is:", customer_total)

    next_customer = input("Next customer? (yes/no): ")

    if next_customer.lower() != "yes":
        billing = False


# ---------- PART 7: the NESTED for report ----------
print("\n=== Grocery Billing Report ===")

bands = [
    ("Low price items", low_price_items),
    ("Medium price items", medium_price_items),
    ("High price items", high_price_items)
]

for band_name, count in bands:
    print(band_name, ":", end=" ")
    for i in range(count):
        print("*", end="")
    print()

print("Customers served:", customers_served)
print("Total sales:", total_sales)
