from flask import Blueprint, jsonify

from services.order_service import (
    get_active_orders,
    prepare_order,
    complete_order
)


queue_bp = Blueprint(
    "queue",
    __name__,
    url_prefix="/queue"
)


def serialize_order(order):

    items = []

    for item in order.order_items:
        items.append({
            "name": item.menu_item_size.menu_item.name,
            "size": item.menu_item_size.size,
            "quantity": item.quantity,
            "unit_price": float(item.unit_price)
        })

    return {
        "id": order.id,
        "queue_number": order.queue_number,
        "status": order.status,
        "total": float(order.total),
        "items": items
    }


@queue_bp.route("", methods=["GET"])
def queue():

    orders = get_active_orders()

    return jsonify({
        "success": True,
        "orders": [
            serialize_order(order)
            for order in orders
        ]
    })


@queue_bp.route("/<int:order_id>/prepare", methods=["POST"])
def prepare(order_id):

    try:
        order = prepare_order(order_id)

        return jsonify({
            "success": True,
            "order": serialize_order(order)
        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "message": str(error)
        }), 400


@queue_bp.route("/<int:order_id>/done", methods=["POST"])
def done(order_id):

    try:
        order = complete_order(order_id)

        return jsonify({
            "success": True,
            "order": serialize_order(order)
        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "message": str(error)
        }), 400