from django.db import models

class Staff(models.Model):
    STAFF_TYPE_CHOICES = [
        ('Tailor', 'Tailor'),
        ('Counter', 'Counter'),
        ('Security', 'Security'),
        ('Manager', 'Manager'),
        ('Designer', 'Designer'),
    ]

    staff_type = models.CharField(max_length=20, choices=STAFF_TYPE_CHOICES)
    name = models.CharField(max_length=100)
    address = models.TextField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.name} - {self.staff_type}"
