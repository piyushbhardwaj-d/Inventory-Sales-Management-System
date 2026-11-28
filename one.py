
import csv
import os

INVENTORY_FILE = "inventory.csv"
SALES_FILE = "sales.csv"


# Create CSV files if they do not exist
def initialize_files():
    if not os.path.exists(INVENTORY_FILE):
        with open(INVENTORY_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Stock", "Price"])

    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Quantity", "Amount"])


# Read inventory
def read_inventory():
    with open(INVENTORY_FILE, "r", newline="") as f:
        return list(csv.DictReader(f))


# Add new item
def add_item():
    items = read_inventory()

    item_id = input("Enter Item ID: ").strip()
    
    if any(item["ID"] == item_id for item in items):
        print("Item ID already exists!")
        return

    name = input("Enter Item Name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        stock = int(input("Enter Stock: "))
        price = float(input("Enter Price: "))

        if stock < 0 or price < 0:
            print("Stock and price cannot be negative!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    with open(INVENTORY_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([item_id, name, stock, price])

    print("Item added successfully!")


# Display inventory
def display_items():
    items = read_inventory()

    if not items:
        print("Inventory is empty!")
        return

    print("\n--------- INVENTORY ---------")
    print(f"{'ID':<12}{'Name':<15}{'Stock':<10}{'Price':<10}")

    for item in items:
        print(
            f"{item['ID']:<12}"
            f"{item['Name']:<15}"
            f"{item['Stock']:<10}"
            f"{item['Price']:<10}"
        )


# Sell item
def sell_item():
    items = read_inventory()

    item_id = input("Enter Item ID: ").strip()

    for item in items:
        if item["ID"] == item_id:

            try:
                quantity = int(input("Enter Quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero!")
                    return

            except ValueError:
                print("Invalid quantity!")
                return

            stock = int(item["Stock"])

            if stock < quantity:
                print("Not enough stock available!")
                return

            item["Stock"] = str(stock - quantity)

            amount = quantity * float(item["Price"])

            # Update inventory
            save_inventory(items)

            # Save sales record
            with open(SALES_FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([
                    item["ID"],
                    item["Name"],
                    quantity,
                    amount
                ])

            print("\nSale Successful!")
            print("Item:", item["Name"])
            print("Quantity:", quantity)
            print("Total Amount:", amount)
            print("Remaining Stock:", item["Stock"])
            return

    print("Item ID not found!")


# Save inventory
def save_inventory(items):
    with open(INVENTORY_FILE, "w", newline="") as f:
        fieldnames = ["ID", "Name", "Stock", "Price"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(items)


# Update item
def update_item():
    items = read_inventory()

    item_id = input("Enter Item ID to update: ").strip()

    for item in items:
        if item["ID"] == item_id:

            print("1. Update Name")
            print("2. Update Stock")
            print("3. Update Price")

            choice = input("Enter choice: ")

            if choice == "1":
                name = input("Enter New Name: ").strip()
                if not name:
                    print("Name cannot be empty!")
                    return
                item["Name"] = name

            elif choice == "2":
                try:
                    stock = int(input("Enter New Stock: "))
                    if stock < 0:
                        print("Stock cannot be negative!")
                        return
                    item["Stock"] = str(stock)
                except ValueError:
                    print("Invalid stock!")
                    return

            elif choice == "3":
                try:
                    price = float(input("Enter New Price: "))
                    if price < 0:
                        print("Price cannot be negative!")
                        return
                    item["Price"] = str(price)
                except ValueError:
                    print("Invalid price!")
                    return

            else:
                print("Invalid choice!")
                return

            save_inventory(items)
            print("Item updated successfully!")
            return

    print("Item ID not found!")


# Delete item
def delete_item():
    items = read_inventory()

    item_id = input("Enter Item ID to delete: ").strip()

    new_items = [
        item for item in items
        if item["ID"] != item_id
    ]

    if len(items) == len(new_items):
        print("Item ID not found!")
        return

    save_inventory(new_items)
    print("Item deleted successfully!")


# Sales report
def sales_report():
    total_revenue = 0
    sold_items = {}

    with open(SALES_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)

        print("\n--------- SALES REPORT ---------")

        for sale in reader:
            quantity = int(sale["Quantity"])
            amount = float(sale["Amount"])

            total_revenue += amount

            name = sale["Name"]

            if name not in sold_items:
                sold_items[name] = 0

            sold_items[name] += quantity

            print(
                f"Item: {name} | "
                f"Quantity: {quantity} | "
                f"Revenue: {amount:.2f}"
            )

    print("\nTotal Revenue:", round(total_revenue, 2))

    if sold_items:
        best_seller = max(sold_items, key=sold_items.get)

        print("Best Seller:", best_seller)
        print("Units Sold:", sold_items[best_seller])
    else:
        print("No sales recorded yet!")


# Main menu
def main():
    initialize_files()

    while True:
        print("\n================================")
        print(" INVENTORY + SALES MANAGEMENT")
        print("================================")

        print("1. Add Item")
        print("2. Sell Item")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. Sales Report")
        print("6. Display Inventory")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_item()

        elif choice == "2":
            sell_item()

        elif choice == "3":
            update_item()

        elif choice == "4":
            delete_item()

        elif choice == "5":
            sales_report()

        elif choice == "6":
            display_items()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
