from flask import Blueprint, jsonify, request

from models import MenuItem, MenuItemSize


api_bp = Blueprint(
    "api",
    __name__,
    url_prefix="/api"
)


@api_bp.route("/menu-size", methods=["GET"])
def get_menu_size():

    item_name = request.args.get("item")
    size = request.args.get("size")

    if not item_name or not size:
        return jsonify({
            "success": False,
            "message": "Item and size are required."
        }), 400

    menu_item = (
        MenuItem.query
        .filter_by(name=item_name)
        .first()
    )

    if not menu_item:
        return jsonify({
            "success": False,
            "message": f"Menu item '{item_name}' was not found."
        }), 404

    menu_item_size = (
        MenuItemSize.query
        .filter_by(
            menu_item_id=menu_item.id,
            size=size
        )
        .first()
    )

    if not menu_item_size:
        return jsonify({
            "success": False,
            "message": (
                f"{item_name} does not have "
                f"a '{size}' size."
            )
        }), 404

    return jsonify({
        "success": True,
        "menu_item_size_id": menu_item_size.id,
        "menu_item_id": menu_item.id,
        "name": menu_item.name,
        "size": menu_item_size.size,
        "price": float(menu_item_size.price)
    })

