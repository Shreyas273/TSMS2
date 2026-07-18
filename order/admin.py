from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('customer', 'amount', 'paid', 'completed', 'date_received', 'date_collected')
    list_filter = ('completed', 'date_received')
    search_fields = ('customer__full_name', 'description')

