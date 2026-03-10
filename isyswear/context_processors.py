def global_context(request):
    # Provide safe defaults used by templates to avoid attribute errors
    cart_items_count = 0
    total_spent = 0
    completed_orders = 0

    class EmptyOrders:
        def all(self):
            return []

        def count(self):
            return 0

    user = request.user
    if getattr(user, 'is_authenticated', False):
        # attach safe attributes to the user object for templates
        try:
            profile = getattr(user, 'profile', None)
            if profile:
                # attach frequently referenced profile fields for templates
                user.full_name = profile.full_name or user.get_full_name() or user.username
                user.phone_number = profile.phone_number or ''
                user.address = profile.address or ''
            else:
                user.full_name = user.get_full_name() or user.username
                user.phone_number = ''
                user.address = ''
        except Exception:
            # fall back to safe defaults
            user.full_name = getattr(user, 'username', '')
            user.phone_number = ''
            user.address = ''

        if not hasattr(user, 'orders'):
            user.orders = EmptyOrders()

    return {
        'cart_items_count': cart_items_count,
        'total_spent': total_spent,
        'completed_orders': completed_orders,
    }
