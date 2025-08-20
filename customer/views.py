from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Customer, Measurement
from .forms import CustomerForm, MeasurementForm
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from .models import Customer

@login_required
def add_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save() 
            return redirect('add_measurement', customer_id=customer.id)  
    else:
        form = CustomerForm()

    return render(request, 'customer/add_customer.html', {'form': form})


@login_required
def add_measurement(request, customer_id):
    customer = Customer.objects.get(id=customer_id)

    if request.method == "POST":
        form = MeasurementForm(request.POST)
        if form.is_valid():
            measurement = form.save(commit=False)
            measurement.customer = customer
            measurement.save()
            return redirect('dashboard') 

    else:
        form = MeasurementForm()

    return render(request, 'customer/add_measurement.html', {'form': form, 'customer': customer})


@login_required
def view_customers(request):
    customers = Customer.objects.all()  
    return render(request, 'customer/view_customers.html', {'customers': customers})

@login_required
def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    customer.delete()
    return redirect('view_customers')

@login_required
def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    customer.delete()
    messages.success(request, f'Customer "{customer.full_name}" deleted successfully.')
    return redirect('view_customers')

@login_required
def edit_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer details updated successfully!")
            return redirect('view_customers')
    else:
        form = CustomerForm(instance=customer)

    return render(request, 'customer/edit_customer.html', {'form': form, 'customer': customer})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Customer, Measurement
from .forms import MeasurementForm

def edit_measurement(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    # Fetch the measurement if it exists, otherwise create a new one
    measurement, created = Measurement.objects.get_or_create(customer=customer)

    if request.method == "POST":
        form = MeasurementForm(request.POST, instance=measurement)
        if form.is_valid():
            form.save()
            return redirect('view_customers')  # Redirect back to customer list after saving
    else:
        form = MeasurementForm(instance=measurement)  # Pre-fill form with existing data

    return render(request, 'customer/edit_measurement.html', {'form': form, 'customer': customer})
