from flask import Blueprint, jsonify, session, request

from models import MenuItemSize


cart_bp = Blueprint(
    "cart",
    __name__,
    url_prefix="/cart"
)


def get_cart_data():
    cart = session.get("cart", {})

    items = []
    total = 0

    for size_id, data in cart.items():

        size = MenuItemSize.query.get(int(size_id))

        if not size:
            continue

        quantity = int(data.get("quantity", 1))

        item_total = float(size.price) * quantity

        items.append({
            "menu_item_size_id": size.id,
            "name": size.menu_item.name,
            "size": size.size,
            "price": float(size.price),
            "quantity": quantity,
            "item_total": item_total
        })

        total += item_total

    return {
        "items": items,
        "total": total,
        "item_count": sum(
            item["quantity"] for item in items
        )
    }


@cart_bp.route("/add", methods=["POST"])
def add_to_cart():

    size_id = request.form.get(
        "menu_item_size_id",
        type=int
    )

    if not size_id:
        return jsonify({
            "success": False,
            "message": "Missing menu item size."
        }), 400

    size = MenuItemSize.query.get(size_id)

    if not size:
        return jsonify({
            "success": False,
            "message": "Menu item size not found."
        }), 404

    cart = session.get("cart", {})

    key = str(size.id)

    if key in cart:
        cart[key]["quantity"] += 1

    else:
        cart[key] = {
            "quantity": 1
        }

    session["cart"] = cart
    session.modified = True

    return jsonify({
        "success": True,
        "cart": get_cart_data()
    })


@cart_bp.route("", methods=["GET"])
def get_cart():

    return jsonify({
        "success": True,
        "cart": get_cart_data()
    })


@cart_bp.route("/update", methods=["POST"])
def update_cart():

    size_id = request.form.get(
        "menu_item_size_id",
        type=int
    )

    quantity = request.form.get(
        "quantity",
        type=int
    )

    cart = session.get("cart", {})

    key = str(size_id)

    if key not in cart:
        return jsonify({
            "success": False,
            "message": "Item not in cart."
        }), 404

    if quantity <= 0:
        cart.pop(key)

    else:
        cart[key]["quantity"] = quantity

    session["cart"] = cart
    session.modified = True

    return jsonify({
        "success": True,
        "cart": get_cart_data()
    })


@cart_bp.route("/remove", methods=["POST"])
def remove_from_cart():

    size_id = request.form.get(
        "menu_item_size_id",
        type=int
    )

    cart = session.get("cart", {})

    cart.pop(str(size_id), None)

    session["cart"] = cart
    session.modified = True

    return jsonify({
        "success": True,
        "cart": get_cart_data()
    })


@cart_bp.route("/clear", methods=["POST"])
def clear_cart():

    session.pop("cart", None)

    return jsonify({
        "success": True,
        "cart": get_cart_data()
    })