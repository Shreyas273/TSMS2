from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def home_redirect(request):
    return redirect('login')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),  # Changed from 'auth/' to 'accounts/'
    path('customer/', include('customer.urls')),
    path('order/', include('order.urls')),
    path('staff/', include('staff.urls')),
    path('', home_redirect, name='home'),  # Redirect root URL to login page
   
]