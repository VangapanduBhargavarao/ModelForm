from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=50)
    phone=models.CharField(max_length=20)
    address=models.TextField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)

