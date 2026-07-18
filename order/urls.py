from django.urls import path
from .views import add_order,view_orders,edit_order

urlpatterns = [
    path('add-order/', add_order, name='add_order'),
     path('view-orders/', view_orders, name='view_orders'),
     path('orders/edit/<int:order_id>/', edit_order, name='edit_order'),
]
