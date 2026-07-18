from django.db import models


from django.db import models

class Customer(models.Model):
    full_name = models.CharField(max_length=255)
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    city = models.CharField(max_length=100)
    email = models.EmailField()
    comment = models.TextField(blank=True, null=True)
    sex = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female')])

    def __str__(self):
        return self.full_name


class Measurement(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE)

    # Trouser Measurements
    waist = models.FloatField(default=0.0)
    hips = models.FloatField(default=0.0)
    crotch = models.FloatField(default=0.0)
    thigh_width = models.FloatField(default=0.0)
    trouser_length = models.FloatField(default=0.0)
    inseam = models.FloatField(default=0.0)
    knee = models.FloatField(default=0.0)
    half_hem = models.FloatField(default=0.0)

    # Suit Measurements
    neck = models.FloatField(default=0.0)
    chest = models.FloatField(default=0.0)
    stomach = models.FloatField(default=0.0)
    waist_measurement = models.FloatField(default=0.0)
    hips_measurement = models.FloatField(default=0.0)
    shoulder = models.FloatField(default=0.0)
    jacket_length = models.FloatField(default=0.0)
    sleeve_length = models.FloatField(default=0.0)
    wrist = models.FloatField(default=0.0)
    vest_length = models.FloatField(default=0.0)

    def __str__(self):
        return f"Measurements for {self.customer.full_name}"
