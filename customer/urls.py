from django.urls import path
from .views import add_customer, add_measurement, view_customers, delete_customer, edit_customer,edit_measurement


urlpatterns = [
    path('add-customer/', add_customer, name='add_customer'),
    path('add-measurement/<int:customer_id>/', add_measurement, name='add_measurement'),
    path('view-customers/', view_customers, name='view_customers'),
    path('edit-measurement/<int:customer_id>/', edit_measurement, name='edit_measurement'),
    path('delete-customer/<int:customer_id>/', delete_customer, name='delete_customer'),
    path('delete-customer/<int:customer_id>/', delete_customer, name='delete_customer'),
    path('edit-customer/<int:customer_id>/', edit_customer, name='edit_customer'),
]



