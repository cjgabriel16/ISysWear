from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db.models import Sum
from django.http import Http404
from django.shortcuts import render

from products.models import Uniform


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

    # Orders KPIs (placeholder - the project currently doesn't persist orders)
    # Cart is session-based, and order pages are static; so we show "Not available yet".
    orders_total = None
    revenue_total = None

    context = {
        "kpis": {
            "users_total": users_total,
            "staff_total": staff_total,
            "products_total": products_total,
            "total_stock": total_stock,
            "orders_total": orders_total,
            "revenue_total": revenue_total,
        }
    }
    return render(request, "adminpanel/dashboard.html", context)


@admin_required
def users_list(request):
    qs = User.objects.all().order_by("-date_joined")
    return render(request, "adminpanel/users_list.html", {"users": qs})


@admin_required
def user_detail(request, user_id: int):
    user = User.objects.filter(id=user_id).first()
    if not user:
        raise Http404("User not found")
    profile = getattr(user, "profile", None)
    return render(
        request,
        "adminpanel/user_detail.html",
        {"u": user, "profile": profile},
    )


@admin_required
def products_list(request):
    qs = Uniform.objects.all().order_by("-created_at")
    return render(request, "adminpanel/products_list.html", {"products": qs})


@admin_required
def product_detail(request, product_id: int):
    product = Uniform.objects.filter(id=product_id).first()
    if not product:
        raise Http404("Product not found")
    return render(request, "adminpanel/product_detail.html", {"p": product})


@admin_required
def orders_list(request):
    # Placeholder list since there is no Order model yet.
    # If you later add an Order/OrderItem model, wire it here.
    return render(request, "adminpanel/orders_list.html", {"orders": []})


@admin_required
def order_detail(request, order_id: int):
    # Placeholder since there is no Order model yet.
    return render(request, "adminpanel/order_detail.html", {"order_id": order_id})
