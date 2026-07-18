from django.shortcuts import render, redirect, get_object_or_404
from .forms import StaffForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Staff


def staff_management(request):
    return render(request, 'staff/staff_management.html')

from django.shortcuts import render, redirect
from .forms import StaffForm

def add_staff(request):
    if request.method == "POST":
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('staff_management')  # Redirect to staff management page after adding staff
    else:
        form = StaffForm()

    return render(request, 'staff/add_staff.html', {'form': form})


def view_staff(request):
    staff_members = Staff.objects.all()
    return render(request, 'staff/view_staff.html', {'staff_members': staff_members})

def edit_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)
    if request.method == "POST":
        form = StaffForm(request.POST, instance=staff)
        if form.is_valid():
            form.save()
            return redirect('view_staff')
    else:
        form = StaffForm(instance=staff)

    return render(request, 'staff/edit_staff.html', {'form': form})

def delete_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)
    staff.delete()
    return redirect('view_staff')

