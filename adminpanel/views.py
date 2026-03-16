from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Sum
from django.http import Http404
from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect

from products.models import Uniform
from orders.models import Order


def _is_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


def admin_required(view_func):
    return login_required(user_passes_test(_is_admin)(view_func))


def _safe_int(value, default=0):
    try:
        return int(value)
    except Exception:
        return default


@admin_required
def dashboard(request):
    # Users KPIs (real)
    users_total = User.objects.count()
    staff_total = User.objects.filter(is_staff=True).count()

    # Products KPIs (real)
    products_total = Uniform.objects.count()
    total_stock = Uniform.objects.aggregate(total=Sum("stock")).get("total") or 0

    # Orders KPIs (now using real Order model)
    orders_total = Order.objects.count()
    revenue_total = Order.objects.aggregate(total=Sum("total_amount")).get("total") or 0
    
    # Latest orders
    latest_orders = Order.objects.all().order_by("-order_date")[:5]

    context = {
        "kpis": {
            "users_total": users_total,
            "staff_total": staff_total,
            "products_total": products_total,
            "total_stock": total_stock,
            "orders_total": orders_total,
            "revenue_total": revenue_total,
        },
        "latest_orders": latest_orders,
        "total_users": users_total,
        "total_orders": orders_total,
        "total_revenue": revenue_total or 0,
    }
    return render(request, "adminpanel/dashboard.html", context)

@admin_required
def reports(request):
    from django.contrib.auth.models import User
    from products.models import Uniform
    from orders.models import Order
    from django.utils import timezone
    from datetime import timedelta
    
    total_users = User.objects.count()
    total_orders = Order.objects.count()
    total_revenue = Order.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    # Top products by sold
    top_products = Uniform.objects.order_by('-stock')[:5]
    
    # Recent activity (simplified - orders as activity)
    recent_activity = [{
        'user': order.user if hasattr(order, 'user') else User.objects.first(),
        'action': f'Order #{order.id} {"completed" if order.status == "delivered" else order.status}',
        'timestamp': order.order_date
    } for order in Order.objects.order_by('-order_date')[:10]]
    
    context = {
        'total_users': total_users,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'avg_order_value': avg_order_value,
        'top_products': top_products,
        'recent_activity': recent_activity,
    }
    return render(request, 'adminpanel/reports.html', context)


@admin_required
def users_list(request):
    qs = User.objects.all().order_by("-date_joined")
    return render(request, "adminpanel/users.html", {"users": qs})


@admin_required
def user_detail(request, user_id: int):
    user = get_object_or_404(User, id=user_id)
    profile = getattr(user, "profile", None)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'toggle_staff' and not user.is_superuser:
            user.is_staff = not user.is_staff
            user.save()
            messages.success(request, f'User staff status toggled to { "enabled" if user.is_staff else "disabled" }')
        elif action == 'toggle_active':
            user.is_active = not user.is_active
            user.save()
            messages.success(request, f'User account {"activated" if user.is_active else "deactivated"}')
            if not user.is_active:
                logout(request) if request.user.id == user_id else None
        return redirect('adminpanel:user_detail', user_id=user_id)
    
    profile = getattr(user, "profile", None)
    return render(
        request,
        "adminpanel/user_detail.html",
        {"u": user, "profile": profile},
    )


@admin_required
def products_list(request):
    qs = Uniform.objects.all().order_by("-created_at")
    return render(request, "adminpanel/products.html", {"products": qs})


@admin_required
def product_detail(request, product_id: int):
    product = Uniform.objects.filter(id=product_id).first()
    if not product:
        raise Http404("Product not found")
    return render(request, "adminpanel/product_detail.html", {"p": product})


@admin_required
def orders_list(request):
    # Get all orders, ordered by most recent
    orders = Order.objects.all().order_by("-order_date")
    return render(request, "adminpanel/orders.html", {"orders": orders})


@admin_required
def order_detail(request, order_id: int):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "adminpanel/order_detail.html", {"order": order})


@admin_required
def update_order_status(request, order_id: int):
    if request.method == 'POST':
        order = get_object_or_404(Order, id=order_id)
        new_status = request.POST.get('status')
        if new_status:
            order.status = new_status
            order.save()
        return redirect('adminpanel:order_detail', order_id=order_id)
    return redirect('adminpanel:orders_list')

def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and _is_admin(user):
            login(request, user)
            messages.success(request, 'Admin login successful.')
            return redirect('adminpanel:dashboard')
        else:
            messages.error(request, 'Invalid admin credentials or insufficient permissions.')
    return render(request, 'adminpanel/admin_login.html')

@admin_required
def student_orders(request):
    """List non-staff users (students) who have placed orders"""
    students = User.objects.filter(
        is_staff=False, 
        is_superuser=False,
        orders__isnull=False
    ).distinct().prefetch_related('orders', 'profile').order_by('-id')
    return render(request, 'adminpanel/student_orders.html', {'students': students})

@admin_required
def student_order_detail(request, user_id):
    """Detail for a student: profile + their orders"""
    user = get_object_or_404(User, id=user_id, is_staff=False)
    profile = getattr(user, 'profile', None)
    orders = user.orders.all().order_by('-order_date')
    return render(request, 'adminpanel/student_order_detail.html', {
        'student': user,
        'profile': profile,
        'orders': orders
    })
