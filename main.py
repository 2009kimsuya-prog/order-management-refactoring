from order_app.models import OrderItem
from order_app.repository import JsonOrderRepository
from order_app.service import OrderService


def main() -> None:
    service = OrderService(JsonOrderRepository())
    print("Order Management System")
    print("1. Create demo order")
    print("2. List orders")
    print("3. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        customer = input("Customer name: ")
        item_name = input("Item name: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
        order = service.create_order(customer, [OrderItem(item_name, price, quantity)])
        print(f"Created order {order.id}, total: {order.total:.2f}")
    elif choice == "2":
        for order in service.list_orders():
            print(f"{order.id} | {order.customer} | {order.total:.2f} | {order.status}")
    elif choice == "3":
        print("Bye!")
    else:
        print("Unknown option")


if __name__ == "__main__":
    main()
