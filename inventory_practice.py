"""Practice inventory loops, return values, and function arguments."""


def can_ship(ordered_pens, available_pens):
    return ordered_pens <= available_pens


def restock_items(stock, minimum_quantity):
    items = []
    for product, quantity in stock.items():
        if quantity < minimum_quantity:
            items.append(product)
    return items


def print_order_summary(*products, order_id, **details):
    print(f"Order {order_id}: {', '.join(products)}")
    for label, value in details.items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    available_pens = 5
    # Try a smaller order, an exact match, and an order that exceeds stock.
    for ordered_pens in (3, 5, 7):
        result = can_ship(ordered_pens, available_pens)
        print(f"Can ship {ordered_pens} pens? {result}")
        if result:
            print("Pens left:", available_pens - ordered_pens)

    stock = {"pens": 5, "notebooks": 2, "erasers": 0, "markers": 3}
    print("Restock:", ", ".join(restock_items(stock, minimum_quantity=3)))

    print_order_summary("pens", "notebooks", order_id=101, priority="standard")
