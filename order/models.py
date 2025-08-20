from django.db import models
from customer.models import Customer

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)  # Select Customer
    description = models.TextField()  # Order Description
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # Order Amount
    paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)  # Amount Paid
    date_received = models.DateField()  # Order Date
    completed = models.BooleanField(default=False)  # Order Completed (Yes/No)
    date_collected = models.DateField(blank=True, null=True)  # Order Collected Date (Optional)

    def __str__(self):
        return f"Order for {self.customer.full_name} - {self.amount}"
