from datetime import datetime

from database import db
from models import Order, OrderItem, MenuItemSize


def get_next_queue_number():
    latest = (
        Order.query
        .order_by(Order.queue_number.desc())
        .first()
    )

    if not latest:
        return 1

    return latest.queue_number + 1


def create_order(cart):
    """
    Create an Order and its OrderItems from the session cart.

    cart format:
    {
        "1": {"quantity": 2},
        "11": {"quantity": 1}
    }
    """

    if not cart:
        raise ValueError("Cart is empty.")

    order = Order(
        queue_number=get_next_queue_number(),
        status="Pending",
        total=0,
        created_at=datetime.utcnow()
    )

    db.session.add(order)

    total = 0

    for size_id, cart_item in cart.items():
        size = db.session.get(MenuItemSize, int(size_id))

        if not size:
            raise ValueError(
                f"Menu item size {size_id} was not found."
            )

        quantity = int(cart_item.get("quantity", 1))

        if quantity <= 0:
            continue

        unit_price = size.price
        item_total = unit_price * quantity

        order_item = OrderItem(
            order=order,
            menu_item_size_id=size.id,
            quantity=quantity,
            unit_price=unit_price
        )

        db.session.add(order_item)

        total += item_total

    order.total = total

    db.session.commit()

    return order


def get_pending_orders():
    return (
        Order.query
        .filter_by(status="Pending")
        .order_by(Order.created_at.asc())
        .all()
    )


def get_preparing_orders():
    return (
        Order.query
        .filter_by(status="Preparing")
        .order_by(Order.created_at.asc())
        .all()
    )


def get_active_orders():
    return (
        Order.query
        .filter(
            Order.status.in_(["Pending", "Preparing"])
        )
        .order_by(Order.created_at.asc())
        .all()
    )


def prepare_order(order_id):
    order = db.session.get(Order, order_id)

    if not order:
        raise ValueError("Order not found.")

    if order.status != "Pending":
        raise ValueError(
            "Only pending orders can be prepared."
        )

    order.status = "Preparing"

    db.session.commit()

    return order


def complete_order(order_id):
    order = db.session.get(Order, order_id)

    if not order:
        raise ValueError("Order not found.")

    if order.status != "Preparing":
        raise ValueError(
            "Only preparing orders can be completed."
        )

    order.status = "Completed"

    db.session.commit()

    return order