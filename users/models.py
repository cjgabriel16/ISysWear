from django.db import models
from django.contrib.auth.models import User
import uuid
from django.utils import timezone


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=150, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    assigned_products = models.ManyToManyField('products.Uniform', blank=True, related_name='assigned_students')

    def __str__(self):
        return f"Profile: {self.user.username}"


# EmailVerification model previously tracked a token for confirming a
# user's email address.  Since the application no longer requires email
# confirmation, the class has been removed.  You can delete the associated
# database table by creating and applying a migration:
#
#     python manage.py makemigrations users
#     python manage.py migrate
#
# (Alternatively, keep the table as an audit record; it no longer affects any
# code.)
