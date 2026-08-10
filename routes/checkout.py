from flask import Blueprint, jsonify, session

from services.order_service import create_order


checkout_bp = Blueprint(
    "checkout",
    __name__,
    url_prefix="/checkout"
)


@checkout_bp.route("", methods=["POST"])
def checkout():

    cart = session.get("cart", {})

    if not cart:
        return jsonify({
            "success": False,
            "message": "Your cart is empty."
        }), 400

    try:

        order = create_order(cart)

        session.pop("cart", None)

        return jsonify({
            "success": True,
            "order": {
                "id": order.id,
                "queue_number": order.queue_number,
                "status": order.status,
                "total": float(order.total)
            }
        })

    except Exception as error:

        return jsonify({
            "success": False,
            "message": str(error)
        }), 400