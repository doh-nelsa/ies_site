def cart_summary(request):
    """Expose the session basket quantity to every site header."""
    cart = request.session.get("shopping_cart", {})
    count = 0
    for quantity in cart.values():
        try:
            count += max(0, int(quantity))
        except (TypeError, ValueError):
            continue
    return {"cart_count": count}
