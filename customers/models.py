from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=150)
    total_purchases = models.IntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    last_purchase_date = models.DateField()
    city = models.CharField(max_length=50)

    class Meta:
        db_table = 'customers'
