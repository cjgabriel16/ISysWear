
from django.db import models

class Order(models.Model):
    customer_name = models.CharField(max_length=255)
    email = models.EmailField()
    address = models.TextField()
    product_id = models.IntegerField()  # Assuming products are identified by an integer ID
    quantity = models.PositiveIntegerField()
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=100)

    def __str__(self):
        return f'Order {self.id} - {self.customer_name}'
