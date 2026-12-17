import json
import os
import datetime
import random
import sys
import math

ORDERS_FILE = "orders.json"
TAX = 0.12

def add_order(customer, items, discount=0, orders=[]):
    # Legacy version: validation, calculations, storage and output are mixed.
    try:
        if customer == "":
            print("Customer is empty")
            return orders
        if len(items) == 0:
            print("No items")
            return orders

        total = 0
        for item in items:
            if "name" not in item or "price" not in item or "qty" not in item:
                print("Bad item")
                return orders
            if item["price"] < 0 or item["qty"] <= 0:
                print("Bad price or quantity")
                return orders
            total = total + item["price"] * item["qty"]

        if discount == 0:
            total = total
        elif discount == 5:
            total = total * 0.95
        elif discount == 10:
            total = total * 0.90
        elif discount == 15:
            total = total * 0.85
        elif discount == 20:
            total = total * 0.80
        else:
            print("Unknown discount")
            return orders

        if total > 1000:
            total = total * 0.97
        if total > 500:
            total = total * 0.99

        tax = total * TAX
        final_total = round(total + tax, 2)

        order = {
            "id": str(random.randint(10000, 99999)),
            "customer": customer,
            "items": items,
            "discount": discount,
            "subtotal": round(total, 2),
            "tax": round(tax, 2),
            "total": final_total,
            "status": "new",
            "created_at": str(datetime.datetime.now())
        }
        orders.append(order)

        if os.path.exists(ORDERS_FILE):
            f = open(ORDERS_FILE, "r", encoding="utf-8")
            old_data = json.load(f)
            f.close()
            if type(old_data) == list:
                for old_order in old_data:
                    orders.append(old_order)

        f = open(ORDERS_FILE, "w", encoding="utf-8")
        json.dump(orders, f, ensure_ascii=False, indent=2)
        f.close()

        print("Order created!")
        print("Customer:", customer)
        print("Subtotal:", total)
        print("Tax:", tax)
        print("Total:", final_total)
        return orders
    except:
        print("Something went wrong")
        return orders

def find_order(order_id, orders=[]):
    # Duplicated file-reading logic and another mutable default.
    if os.path.exists(ORDERS_FILE):
        file = open(ORDERS_FILE, "r", encoding="utf-8")
        try:
            data = json.load(file)
            file.close()
            for order in data:
                if order["id"] == str(order_id):
                    return order
        except:
            file.close()
            print("Cannot read orders")
    for order in orders:
        if order["id"] == str(order_id):
            return order
    return None

def update_status(order_id, status):
    allowed = ["new", "paid", "shipped", "cancelled", "completed"]
    if status not in allowed:
        print("Wrong status")
        return False
    if os.path.exists(ORDERS_FILE):
        f = open(ORDERS_FILE, "r", encoding="utf-8")
        try:
            orders = json.load(f)
            f.close()
            found = False
            for order in orders:
                if order["id"] == str(order_id):
                    order["status"] = status
                    found = True
            if found:
                f = open(ORDERS_FILE, "w", encoding="utf-8")
                json.dump(orders, f, ensure_ascii=False, indent=2)
                f.close()
                print("Status updated")
                return True
        except:
            print("Update failed")
    print("Order not found")
    return False

def show_orders():
    if not os.path.exists(ORDERS_FILE):
        print("No orders")
        return
    f = open(ORDERS_FILE, "r", encoding="utf-8")
    try:
        orders = json.load(f)
        f.close()
        if len(orders) == 0:
            print("No orders")
        else:
            for order in orders:
                print("--------------------")
                print("ID:", order["id"])
                print("Customer:", order["customer"])
                print("Total:", order["total"])
                print("Status:", order["status"])
    except:
        f.close()
        print("File error")

def menu():
    orders = []
    while True:
        print("\nORDER SERVICE")
        print("1. Add order")
        print("2. Find order")
        print("3. Update status")
        print("4. Show orders")
        print("5. Exit")
        choice = input("Choose: ")
        if choice == "1":
            customer = input("Customer: ")
            count = int(input("How many item types? "))
            items = []
            for i in range(count):
                name = input("Item name: ")
                price = float(input("Price: "))
                qty = int(input("Quantity: "))
                items.append({"name": name, "price": price, "qty": qty})
            discount = int(input("Discount (0, 5, 10, 15, 20): "))
            add_order(customer, items, discount, orders)
        elif choice == "2":
            order_id = input("Order ID: ")
            result = find_order(order_id, orders)
            if result:
                print(result)
            else:
                print("Not found")
        elif choice == "3":
            order_id = input("Order ID: ")
            status = input("New status: ")
            update_status(order_id, status)
        elif choice == "4":
            show_orders()
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Unknown command")

if __name__ == "__main__":
    menu()
