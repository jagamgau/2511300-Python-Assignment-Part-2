# Assignment — Part 2: Data Structures

import copy  # I use this for deepcopy in Task 3.


#Provided Data

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# Task 1 - Explore the Menu

def task1_explore_menu():
    # I collect the unique categories first so I can group items by category.
    categories = []
    for item_name, details in menu.items():
        cat = details["category"]
        if cat not in categories:
            categories.append(cat)

    # Now I loop over each category and print its items in that category.
    for cat in categories:
        print(f"===== {cat} =====")
        for item_name, details in menu.items():
            if details["category"] == cat:
                # I format the availability as a label to match the example.
                status = "[Available]" if details["available"] else "[Unavailable]"
                # I format the price to two decimals and add the rupee symbol.
                price_str = f"₹{details['price']:.2f}"
                # I left-align the item name so the columns look neat.
                print(f"{item_name:<15} {price_str:<10} {status}")
        print()  # blank line between categories

if __name__ == "__main__":
    print("--- Task 1: Explore Menu ---")
    task1_explore_menu()

    # Total number of items is just the size of the menu dictionary.
    total_items = len(menu)

    # I count how many items have available == True.
    available_items = sum(1 for details in menu.values() if details["available"])

    # I use max() with a key function to find the item with the highest price.
    most_expensive_item = max(menu.items(), key=lambda pair: pair[1]["price"])
    expensive_name = most_expensive_item[0]
    expensive_price = most_expensive_item[1]["price"]

    print(f"Total number of items: {total_items}")
    print(f"Total available items: {available_items}")
    print(f"Most expensive item: {expensive_name} (₹{expensive_price:.2f})")

    # I loop again to find and print all items priced under ₹150.
    print("Items priced under ₹150:")
    for name, details in menu.items():
        if details["price"] < 150:
            print(f"- {name}: ₹{details['price']:.2f}") 


# Task 2 - Cart Operations

# I represent the cart as a list of dictionaries, as required.
# Each entry: {"item": name, "quantity": q, "price": unit_price}
cart = []

def find_cart_item(cart, item_name):
    """
    Helper to find an item in the cart by name.
    Returns the cart entry if found, else None.
    I separate this so I don't repeat the same loop logic.
    """
    for entry in cart:
        if entry["item"] == item_name:
            return entry
    return None


def add_to_cart(cart, item_name, quantity):
    """
    Adds an item to the cart if it exists in the menu and is available.
    If the item already exists in the cart, I just increase its quantity.
    """
    # Check existence in menu
    if item_name not in menu:
        print(f"Cannot add '{item_name}': item not found in menu.")
        return

    item_details = menu[item_name]

    # Check availability flag from menu
    if not item_details["available"]:
        print(f"Cannot add '{item_name}': item is unavailable.")
        return

    # Get unit price from menu data so price is consistent
    unit_price = item_details["price"]

    existing_entry = find_cart_item(cart, item_name)
    if existing_entry:
        # Update quantity instead of adding a duplicate entry
        existing_entry["quantity"] += quantity
        print(f"Updated '{item_name}' quantity to {existing_entry['quantity']}.")
    else:
        # Create a new cart entry
        cart.append({
            "item": item_name,
            "quantity": quantity,
            "price": unit_price
        })
        print(f"Added '{item_name}' x{quantity} to cart.")


def remove_from_cart(cart, item_name):
    """
    Removes an item from the cart by name.
    If it is not present, I print a message and do nothing.
    """
    for i, entry in enumerate(cart):
        if entry["item"] == item_name:
            cart.pop(i)
            print(f"Removed '{item_name}' from cart.")
            return
    print(f"Cannot remove '{item_name}': not found in cart.")


def update_quantity(cart, item_name, new_quantity):
    """
    Updates the quantity of an existing cart item.
    If new_quantity is 0 or less, I remove the item.
    """
    entry = find_cart_item(cart, item_name)
    if not entry:
        print(f"Cannot update '{item_name}': not found in cart.")
        return

    if new_quantity <= 0:
        # Treat non-positive quantity as removal
        remove_from_cart(cart, item_name)
    else:
        entry["quantity"] = new_quantity
        print(f"Quantity for '{item_name}' updated to {new_quantity}.")

def print_cart(cart):
    """
    I use this helper to print the current state of the cart
    after each operation so I can see what changed.
    """
    if not cart:
        print("Cart is empty.")
        return

    print("Current cart:")
    for entry in cart:
        item = entry["item"]
        qty = entry["quantity"]
        price = entry["price"]
        line_total = price * qty
        print(f"- {item}: x{qty} @ ₹{price:.2f} = ₹{line_total:.2f}")
    print()

def task2_cart_operations():
    """
    This function simulates all the required cart operations
    in the order given by the assignment, printing the cart
    after each step and returning the final cart.
    """
    # I reuse the global cart list defined above.
    global cart
    cart = []  # start empty each time

    # 1) Add "Paneer Tikka" x 2
    add_to_cart(cart, "Paneer Tikka", 2)
    print_cart(cart)

    # 2) Add "Gulab Jamun" x 1
    add_to_cart(cart, "Gulab Jamun", 1)
    print_cart(cart)

    # 3) Add "Paneer Tikka" x 1 -> quantity should become 3
    add_to_cart(cart, "Paneer Tikka", 1)
    print_cart(cart)

    # 4) Try to add "Mystery Burger" -> does not exist in menu
    add_to_cart(cart, "Mystery Burger", 1)
    print_cart(cart)

    # 5) Try to add "Chicken Wings" -> exists but unavailable
    add_to_cart(cart, "Chicken Wings", 1)
    print_cart(cart)

    # 6) Remove "Gulab Jamun"
    remove_from_cart(cart, "Gulab Jamun")
    print_cart(cart)

    # After all operations, print final order summary
    print_order_summary(cart)

    # Return final cart so Task 3 can use it
    return cart

def print_order_summary(cart):
    """
    Prints a formatted order summary with subtotal, GST, and total.
    """
    print("========= Order Summary =========")

    subtotal = 0.0
    for entry in cart:
        item = entry["item"]
        qty = entry["quantity"]
        price = entry["price"]
        line_total = price * qty
        subtotal += line_total
        print(f"{item:<15} x{qty:<3} ₹{line_total:7.2f}")

    print("\n---------------------------------")
    gst = subtotal * 0.05  # 5% GST
    total = subtotal + gst

    print(f"Subtotal:{'':18}₹{subtotal:7.2f}")
    print(f"GST (5%):{'':18}₹{gst:7.2f}")
    print(f"Total Payable:{'':13}₹{total:7.2f}")
    print("=================================")

if __name__ == "__main__":
    print("--- Task 1: Explore Menu ---")
    task1_explore_menu()

    print("\n--- Task 2: Cart Operations ---")
    final_cart = task2_cart_operations()

# Task 3 - Inventory Tracker with Deep Copy

def task3_inventory_tracker(final_cart):
    """
    Uses a deep copy of inventory, demonstrates that the backup is independent,
    then deducts stock based on the final cart and prints reorder alerts.
    """
    # 1) Deep copy inventory
    # I use deepcopy because inventory is a nested dict and I want an
    # independent copy that doesn't change when inventory changes.
    inventory_backup = copy.deepcopy(inventory)

    print("Original inventory stock for Paneer Tikka:", inventory["Paneer Tikka"]["stock"])
    print("Backup inventory stock for Paneer Tikka:", inventory_backup["Paneer Tikka"]["stock"])

    # I manually modify one stock value in the original inventory
    # to show that the backup is unaffected.
    inventory["Paneer Tikka"]["stock"] = 99
    print("\nAfter modifying original inventory:")
    print("Original inventory stock for Paneer Tikka:", inventory["Paneer Tikka"]["stock"])
    print("Backup inventory stock for Paneer Tikka:", inventory_backup["Paneer Tikka"]["stock"])

    # Restore the original value before continuing.
    inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]
    print("\nRestored original inventory for Paneer Tikka.")

    # 2) Simulate order fulfillment using the final cart
    print("\nDeducting stock based on final cart...")
    for entry in final_cart:
        item_name = entry["item"]
        quantity_needed = entry["quantity"]

        # I check if the cart item exists in inventory to be safe.
        if item_name not in inventory:
            print(f"Warning: '{item_name}' not found in inventory. Skipping.")
            continue

        current_stock = inventory[item_name]["stock"]

        if current_stock >= quantity_needed:
            # Enough stock, normal deduction.
            inventory[item_name]["stock"] -= quantity_needed
            print(f"{item_name}: deducted {quantity_needed}, remaining stock = {inventory[item_name]['stock']}.")
        else:
            # Not enough stock: I deduct only what is available and warn.
            print(f"⚠️ Not enough stock for {item_name}: requested {quantity_needed}, available {current_stock}.")
            inventory[item_name]["stock"] = 0
            print(f"{item_name}: deducted only {current_stock}, remaining stock = 0.")

    # 3) Reorder alerts for items at or below reorder_level
    print("\nReorder Alerts:")
    for item_name, details in inventory.items():
        stock = details["stock"]
        reorder_level = details["reorder_level"]
        if stock <= reorder_level:
            print(f"⚠️ Reorder Alert: {item_name} - Only {stock} unit(s) left (reorder level: {reorder_level})")

    # 4) Print both inventory and inventory_backup at the end
    print("\nFinal inventory (after deductions):")
    print(inventory)

    print("\nInventory backup (unchanged):")
    print(inventory_backup)

if __name__ == "__main__":
    print("--- Task 1: Explore Menu ---")
    task1_explore_menu()

    print("\n--- Task 2: Cart Operations ---")
    final_cart = task2_cart_operations()

    print("\n--- Task 3: Inventory Tracker ---")
    task3_inventory_tracker(final_cart)

# Task 4 - Daily Sales Log Analysis

def task4_sales_log_analysis():
    
    # 1) Total revenue per day
    daily_revenue = {}  # I store total revenue for each date here.

    for date, orders in sales_log.items():
        # For each day, I sum the 'total' field of all orders.
        total_for_day = 0.0
        for order in orders:
            total_for_day += order["total"]
        daily_revenue[date] = total_for_day

    print("Revenue per day:")
    for date, total in daily_revenue.items():
        print(f"{date}: ₹{total:.2f}")

    # 2) Best-selling day: the date with the highest total revenue.
    best_day, best_total = max(daily_revenue.items(), key=lambda pair: pair[1])
    print(f"\nBest-selling day: {best_day} with revenue ₹{best_total:.2f}")

    # 3) Most ordered item (by number of orders it appears in)
    item_order_count = {}  # counts in how many orders each item appears

    for date, orders in sales_log.items():
        for order in orders:
            # I use a set so if an item repeats within the same order,
            # it only counts once for that order.
            unique_items_in_order = set(order["items"])
            for item in unique_items_in_order:
                item_order_count[item] = item_order_count.get(item, 0) + 1

    most_ordered_item, max_count = max(item_order_count.items(), key=lambda pair: pair[1])
    print(f"\nMost ordered item: {most_ordered_item} (appears in {max_count} orders)")

        # 4) Add new day 2025-01-05 to sales_log
    sales_log["2025-01-05"] = [
        {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 850.00},
        {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 450.00},
    ]

    # Recalculate revenue per day including the new date.
    daily_revenue = {}
    for date, orders in sales_log.items():
        total_for_day = 0.0
        for order in orders:
            total_for_day += order["total"]
        daily_revenue[date] = total_for_day

    print("\nUpdated revenue per day (after adding 2025-01-05):")
    for date, total in daily_revenue.items():
        print(f"{date}: ₹{total:.2f}")

    best_day, best_total = max(daily_revenue.items(), key=lambda pair: pair[1])
    print(f"\nUpdated best-selling day: {best_day} with revenue ₹{best_total:.2f}")

        # 5) Numbered list of all orders across all dates
    print("\nAll orders (numbered):")
    counter = 1
    for date, orders in sales_log.items():
        for order in orders:
            order_id = order["order_id"]
            total = order["total"]
            items_str = ", ".join(order["items"])
            print(f"{counter}. [{date}] Order #{order_id} — ₹{total:.2f} — Items: {items_str}")
            counter += 1

if __name__ == "__main__":
    print("--- Task 1: Explore Menu ---")
    task1_explore_menu()

    print("\n--- Task 2: Cart Operations ---")
    final_cart = task2_cart_operations()

    print("\n--- Task 3: Inventory Tracker ---")
    task3_inventory_tracker(final_cart)

    print("\n--- Task 4: Sales Log Analysis ---")
    task4_sales_log_analysis()
