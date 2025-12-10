from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.CharField(max_length=50)
    description = models.TextField()
    image = models.ImageField(upload_to="products/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

