

def cart_items_number(request):
    cart = request.session.get('shopping_cart', {})

    return {
        'cart_items_number': sum(cart.values())
    }