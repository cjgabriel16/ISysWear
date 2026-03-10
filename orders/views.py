from django.shortcuts import render, redirect
from .models import Order
from django.http import HttpResponse

def create_order(request):
    if request.method == 'POST':
        # Create new order logic here
        return redirect('list_orders')
    return render(request, 'pages/create_order.html')

def list_orders(request):
    orders = Order.objects.all()
    return render(request, 'pages/order_list.html', {'orders': orders})

def update_order(request, order_id):
    order = Order.objects.get(pk=order_id)
    if request.method == 'POST':
        # Update order logic here
        return redirect('list_orders')
    return render(request, 'pages/update_order.html', {'order': order})

def delete_order(request, order_id):
    order = Order.objects.get(pk=order_id)
    order.delete()
    return redirect('list_orders')

def order_confirmation(request):
    return render(request, 'pages/orderConfirmation.html')

def order_details(request, order_id):
    return render(request, 'pages/orderDetails.html', {'order_id': order_id})

def order_history(request):
    try:
        orders = Order.objects.all().order_by('-order_date')
    except Exception as e:
        orders = []
    return render(request, 'pages/orderHistory.html', {'orders': orders})

