from django.shortcuts import render, redirect, get_object_or_404
from products.views import SAMPLE_UNIFORMS


def cart_view(request):
    # load cart from session, build item list
    raw = request.session.get('cart', {})
    items = []
    total = 0
    for pk_str, qty in raw.items():
        try:
            pk = int(pk_str)
            uniform = next((u for u in SAMPLE_UNIFORMS if u.id == pk), None)
            if uniform is None:
                continue
        except ValueError:
            continue
        item_total = uniform.price * qty
        items.append({
            'uniform': uniform,
            'quantity': qty,
            'total_price': item_total,
        })
        total += item_total
    return render(request, 'pages/cart.html', {'cart_items': items, 'cart_total': total})


def checkout(request):
    # load cart from session, build item list
    raw = request.session.get('cart', {})
    items = []
    total = 0
    for pk_str, qty in raw.items():
        try:
            pk = int(pk_str)
            uniform = next((u for u in SAMPLE_UNIFORMS if u.id == pk), None)
            if uniform is None:
                continue
        except ValueError:
            continue
        item_total = uniform.price * qty
        items.append({
            'uniform': uniform,
            'quantity': qty,
            'total_price': item_total,
        })
        total += item_total
    
    return render(request, 'pages/checkout.html', {'cart_items': items, 'cart_total': total})


def add_to_cart(request, pk):
    # simple session-based handler
    if request.method != 'POST':
        return redirect('uniform_detail', pk=pk)
    
    # Check if uniform exists
    uniform = next((u for u in SAMPLE_UNIFORMS if u.id == pk), None)
    if uniform is None:
        return redirect('uniforms')
    
    try:
        qty = int(request.POST.get('quantity', 1))
        if qty < 1:
            qty = 1
    except ValueError:
        qty = 1
    
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + qty
    request.session['cart'] = cart
    # feedback message (not currently displayed)
    msgs = request.session.get('cart_messages', [])
    msgs.append('Added item to cart.')
    request.session['cart_messages'] = msgs
    return redirect('cart')


def remove_from_cart(request, pk):
    # Remove item from cart
    if request.method != 'POST':
        return redirect('cart')
    
    cart = request.session.get('cart', {})
    pk_str = str(pk)
    if pk_str in cart:
        del cart[pk_str]
        request.session['cart'] = cart
        # feedback message (not currently displayed)
        msgs = request.session.get('cart_messages', [])
        msgs.append('Item removed from cart.')
        request.session['cart_messages'] = msgs
    
    return redirect('cart')
