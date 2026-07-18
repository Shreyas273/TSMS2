from django.shortcuts import render, redirect
from .models import Order
from .forms import OrderForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order
from .forms import OrderForm
from django.shortcuts import render, get_object_or_404, redirect

@login_required
def add_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Order added successfully!")
            return redirect('view_orders')
    else:
        form = OrderForm()

    return render(request, 'order/add_order.html', {'form': form})

@login_required
def view_orders(request):
    orders = Order.objects.all()
    return render(request, 'order/view_orders.html', {'orders': orders})



def edit_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == "POST":
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('view_orders')
    else:
        form = OrderForm(instance=order)

    return render(request, 'orders/edit_order.html', {'form': form})